"""Forja — servidor do experimento final do CIN0055.

Uso:
    python servidor.py --tunel          # sessão de verdade: servidor + link público (cloudflared)
    python servidor.py --ensaio         # sem modelo de linguagem, para testar o fluxo
    python servidor.py --testar         # uma chamada real de cânone + cena, e sai

Precisa de uma chave do OpenRouter (menos no --ensaio): na variável OPENROUTER_API_KEY
ou num arquivo .chave_openrouter nesta pasta, só com a chave dentro.
Só usa a biblioteca padrão do Python.
"""
import argparse
import itertools
import json
import os
import random
import re
import secrets
import shutil
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import conteudo
import motor

AQUI = Path(__file__).resolve().parent
WEB = AQUI / "web"
DADOS = AQUI / "dados"

PROB_CRUZAMENTO = 0.45      # chance de cruzar com alguém numa cena qualquer
FORCAR_APOS = 2             # depois de 2 cenas sozinho, cruza com certeza (se houver alguém)
ATIVO_SEG = 30              # quem não consultou o servidor há 30 s não é puxado para cruzamentos
AUTO_EVENTOS_MAX = 3        # o automático dispara até 3; o 4º fica para o botão

CHAVE = os.environ.get("FORJA_CHAVE") or secrets.token_urlsafe(6)
# medido em 18/11, uma cena: Haiku 2,2 s · Gemini Flash Lite 2,5 s · Sonnet mais lento e mais caro.
# GPT-5 mini saiu da lista: 21 s por cena.
MODELOS_RESERVA = ["anthropic/claude-haiku-5.5", "google/gemini-3.1-flash-lite", "anthropic/claude-sonnet-5.5"]
URL_PUBLICA = {"url": None}
INTERVALO_EVENTO = {"seg": 240}

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass


def agora():
    return time.time()


# ============================================================================ sessão

class Sessao:
    def __init__(self):
        self.lock = threading.RLock()
        self.id = time.strftime("%Y%m%d-%H%M%S")
        self.fase = "espera"
        self.perguntas = conteudo.sortear_perguntas()
        self.jogadores = {}
        self.ordem = []
        self.votos = {}             # código da opção -> [pid]
        self.frases = []            # {id, pid, texto}
        self.canone = None
        self.cobertura = None
        self.tomados = set()        # índices de personagens já escolhidos
        self.eventos = []           # {n, idx, texto, t, auto}
        self.ticker = []
        self.arestas = {}           # "pidA|pidB" -> n
        self.cronica = None
        self.erro_global = None
        self.forjando_desde = None
        self.t_jogo = None
        self.cid = itertools.count(1)
        DADOS.mkdir(exist_ok=True)
        self.arq_log = open(DADOS / f"sessao-{self.id}.jsonl", "a", encoding="utf-8")
        self.registrar("sessao", perguntas=self.perguntas,
                       modelos={"cena": motor.MODELO_CENA, "canone": motor.MODELO_CANONE},
                       ensaio=motor.ENSAIO)

    # ------------------------------------------------------------------ utilidades
    def registrar(self, tipo, **dados):
        linha = {"t": round(agora(), 3), "tipo": tipo, **dados}
        self.arq_log.write(json.dumps(linha, ensure_ascii=False) + "\n")
        self.arq_log.flush()

    def mexeu(self, j):
        j["v"] += 1

    def card(self, j, tipo, **campos):
        c = {"id": next(self.cid), "tipo": tipo, "t": round(agora(), 2), "reacao": None, **campos}
        j["feed"].append(c)
        self.mexeu(j)
        return c

    def info_pers(self, j):
        p = j["personagem"] or {}
        return {"pid": j["id"], "nome": p.get("nome"), "papel": p.get("papel"), "apelido": j["apelido"]}

    # ------------------------------------------------------------------ entrada
    def entrar(self, apelido):
        apelido = re.sub(r"\s+", " ", apelido or "").strip()[:24] or "Alguém"
        with self.lock:
            existentes = {j["apelido"].lower() for j in self.jogadores.values()}
            base, n = apelido, 2
            while apelido.lower() in existentes:
                apelido = f"{base} {n}"
                n += 1
            pid = secrets.token_urlsafe(8)
            self.jogadores[pid] = {
                "id": pid, "apelido": apelido, "t": agora(), "visto": agora(),
                "respostas": {}, "frase": None, "ofertas": [], "personagem": None, "pers_idx": None,
                "feed": [], "v": 1, "gerando": False, "erro": None, "pendente": None,
                "ecos": [], "evento": None, "sozinho": 0, "cruzamentos": 0, "ultimo_par": None,
                "historico": [], "finais": {}, "final_pendente": False, "final_feito": False,
            }
            self.ordem.append(pid)
            if self.canone:
                self.dar_ofertas(self.jogadores[pid])
            self.registrar("entrou", pid=pid, apelido=apelido)
            return pid, apelido

    # ------------------------------------------------------------------ fundação
    def responder(self, j, qid, oid):
        with self.lock:
            if self.fase != "fundacao":
                return "a fundação não está aberta"
            p = next((p for p in self.perguntas if p["id"] == qid), None)
            if not p or oid not in {o["id"] for o in p["opcoes"]}:
                return "opção inválida"
            antigo = j["respostas"].get(qid)
            if antigo and j["id"] in self.votos.get(antigo, []):
                self.votos[antigo].remove(j["id"])
            self.votos.setdefault(oid, []).append(j["id"])
            j["respostas"][qid] = oid
            self.mexeu(j)
            self.registrar("voto", pid=j["id"], q=qid, o=oid)

    def escrever_frase(self, j, texto):
        texto = re.sub(r"\s+", " ", texto or "").strip()[:conteudo.FRASE_MAX]
        with self.lock:
            if self.fase != "fundacao":
                return "a fundação não está aberta"
            existente = next((f for f in self.frases if f["pid"] == j["id"]), None)
            if not texto:
                j["frase"] = ""          # pulou
                if existente:
                    self.frases.remove(existente)
            elif existente:
                existente["texto"] = texto
                j["frase"] = texto
            else:
                self.frases.append({"id": f"F{len(self.frases) + 1}", "pid": j["id"], "texto": texto})
                j["frase"] = texto
            self.mexeu(j)
            self.registrar("frase", pid=j["id"], texto=texto)

    def contribuicoes(self):
        """código -> (texto, [pids]) de tudo o que precisa caber no cânone."""
        out = {}
        for p in self.perguntas:
            for o in p["opcoes"]:
                if self.votos.get(o["id"]):
                    out[o["id"]] = (f"{p['titulo']} {o['texto']}", list(self.votos[o["id"]]))
        for f in self.frases:
            out[f["id"]] = (f["texto"], [f["pid"]])
        return out

    def forjar(self):
        with self.lock:
            if self.fase not in ("fundacao", "espera"):
                return "só dá para forjar a partir da fundação"
            self.fase = "forjando"
            self.forjando_desde = agora()
            self.erro_global = None
            perguntas = json.loads(json.dumps(self.perguntas))
            votos = {k: list(v) for k, v in self.votos.items() if v}
            frases = [{"id": f["id"], "texto": f["texto"]} for f in self.frases]
            n_pers = min(24, max(8, len(self.jogadores) + 4))
            contribs = self.contribuicoes()
        threading.Thread(target=self._forjar, args=(perguntas, votos, frases, n_pers, contribs),
                         daemon=True).start()

    def _forjar(self, perguntas, votos, frases, n_pers, contribs):
        try:
            if not contribs:
                raise motor.FalhaGeracao("ninguém votou ainda")
            canone, info = motor.gerar_canone(perguntas, votos, frases, n_pers)
            self.registrar("canone_bruto", canone=canone, info=info)
            faltando = self._faltando(canone, contribs)
            reparos = 0
            if faltando:
                try:
                    canone, info2 = motor.reparar_canone(canone, faltando, n_pers)
                    reparos = 1
                    self.registrar("canone_reparo", faltando=faltando, canone=canone, info=info2)
                except motor.FalhaGeracao as e:
                    self.registrar("canone_reparo_falhou", erro=str(e))
                faltando = self._faltando(canone, contribs)
            forcadas = []
            for cod, txt in faltando:          # última rede: nada da turma fica de fora
                if cod.startswith("F"):
                    texto = f"Dizem que é verdade: {txt.rstrip('.')}."
                else:
                    texto = f"Há quem jure que existe: {txt.split('? ', 1)[-1].rstrip('.').lower()}."
                canone["leis"].append({"texto": texto, "fontes": [cod]})
                forcadas.append(cod)
        except Exception as e:
            with self.lock:
                self.fase = "fundacao"
                self.erro_global = f"Não deu para forjar: {e}"
                self.registrar("canone_falhou", erro=str(e))
            return
        with self.lock:
            self.canone = canone
            self.cobertura = {"total": len(contribs), "reparos": reparos, "forcadas": forcadas,
                              "segundos": round(agora() - self.forjando_desde, 1)}
            self.fase = "jogo"
            self.t_jogo = agora()
            for pid in self.ordem:
                self.dar_ofertas(self.jogadores[pid])
            self.registrar("canone", canone=canone, cobertura=self.cobertura)

    def _faltando(self, canone, contribs):
        citadas = {f for l in canone["leis"] for f in l["fontes"]}
        return [(cod, txt) for cod, (txt, _) in contribs.items() if cod not in citadas]

    # ------------------------------------------------------------------ personagens
    def dar_ofertas(self, j):
        if not self.canone or j["personagem"]:
            return
        n = len(self.canone["personagens"])
        k = self.ordem.index(j["id"])
        ofertas = [i for i in ((k * 3 + d) % n for d in range(3)) if i not in self.tomados]
        livres = [i for i in range(n) if i not in self.tomados and i not in ofertas]
        random.shuffle(livres)
        while len(ofertas) < 3 and livres:
            ofertas.append(livres.pop())
        j["ofertas"] = ofertas
        self.mexeu(j)

    def ofertas_vivas(self, j):
        vivas = [i for i in j["ofertas"] if i not in self.tomados]
        if len(vivas) < 2 and not j["personagem"]:
            self.dar_ofertas(j)
            vivas = j["ofertas"]
        return [{"idx": i, **self.canone["personagens"][i]} for i in vivas]

    def escolher_personagem(self, j, idx=None, texto=None):
        with self.lock:
            if self.fase != "jogo" or not self.canone:
                return "ainda não"
            if j["personagem"] or j["gerando"]:
                return None
            if texto:
                j["gerando"] = True
                j["erro"] = None
                self.mexeu(j)
                threading.Thread(target=self._personagem_livre, args=(j["id"], texto[:120]), daemon=True).start()
                return None
            if idx is None or not (0 <= idx < len(self.canone["personagens"])):
                return "personagem inválido"
            if idx in self.tomados:
                self.dar_ofertas(j)
                return "alguém pegou esse agora; escolha outro"
            self.tomados.add(idx)
            j["personagem"] = dict(self.canone["personagens"][idx])
            j["pers_idx"] = idx
            self.registrar("personagem", pid=j["id"], idx=idx, personagem=j["personagem"])
            self.iniciar_cena(j, None)

    def _personagem_livre(self, pid, texto):
        try:
            p, info = motor.gerar_personagem(self.canone, texto)
        except Exception as e:
            with self.lock:
                j = self.jogadores[pid]
                j["gerando"] = False
                j["erro"] = "Não consegui criar esse personagem. Tente de novo ou escolha um."
                self.mexeu(j)
            return
        with self.lock:
            j = self.jogadores[pid]
            j["personagem"] = p
            j["gerando"] = False
            self.registrar("personagem", pid=pid, livre=texto, personagem=p, info=info)
            self.iniciar_cena(j, None)

    # ------------------------------------------------------------------ cenas
    def escolher_par(self, a):
        if not a["historico"] or self.fase != "jogo":
            return None
        t = agora()
        cands = [j for j in self.jogadores.values()
                 if j["id"] != a["id"] and j["personagem"] and j["historico"] and t - j["visto"] < ATIVO_SEG]
        if not cands:
            return None
        if a["sozinho"] < FORCAR_APOS and random.random() > PROB_CRUZAMENTO:
            return None
        random.shuffle(cands)
        cands.sort(key=lambda j: (j["id"] == a["ultimo_par"], j["cruzamentos"]))
        return cands[0]

    def iniciar_cena(self, j, escolha):
        """Chamar com o lock. escolha = {"texto", "escrita"} ou None (primeira cena)."""
        if j["gerando"]:
            return
        par = self.escolher_par(j)
        ctx = {
            "canone": self.canone,
            "personagem": dict(j["personagem"]),
            "historico": j["historico"][-4:],
            "escolha": escolha["texto"] if escolha else None,
            "ecos": list(j["ecos"]),
            "evento": j["evento"],
            "encontro": ({"pid": par["id"], "nome": par["personagem"]["nome"],
                          "papel": par["personagem"]["papel"], "situacao": par["historico"][-1]}
                         if par else None),
        }
        j["ecos"], j["evento"] = [], None
        j["gerando"], j["erro"] = True, None
        j["pendente"] = ("cena", escolha)
        self.mexeu(j)
        threading.Thread(target=self._cena, args=(j["id"], ctx, escolha), daemon=True).start()

    def _cena(self, pid, ctx, escolha):
        try:
            r, info = motor.gerar_cena(ctx)
        except Exception as e:
            with self.lock:
                j = self.jogadores[pid]
                j["ecos"] = ctx["ecos"] + j["ecos"]          # devolve o que não foi usado
                j["evento"] = j["evento"] or ctx["evento"]
                j["gerando"] = False
                j["erro"] = "A história engasgou."
                self.mexeu(j)
                self.registrar("cena_falhou", pid=pid, erro=str(e))
            return
        with self.lock:
            j = self.jogadores[pid]
            enc = ctx["encontro"]
            tags = []
            if not ctx["historico"]:
                tags.append("primeira")
            if enc:
                tags.append("cruzamento")
            if ctx["evento"]:
                tags.append("evento")
            if ctx["ecos"]:
                tags.append("apos_eco")
            if escolha:
                tags.append("escrita" if escolha.get("escrita") else "botao")
            if not enc and not ctx["evento"]:
                tags.append("solo")
            par = self.jogadores.get(enc["pid"]) if enc else None
            com = self.info_pers(par) if par else None
            c = self.card(j, "cena", texto=r["cena"], opcoes=r["opcoes"], escolha=None, tags=tags, com=com)
            j["historico"].append(r["resumo"])
            j["gerando"], j["pendente"] = False, None
            if par:
                eco = r["eco"] or f"{j['personagem']['nome']} cruzou o seu caminho: {r['resumo']}"
                self.card(par, "eco", texto=eco, de=self.info_pers(j), tags=["recebido"])
                par["ecos"].append(f"{j['personagem']['nome']} ({j['personagem']['papel']}): {eco}")
                chave = "|".join(sorted([j["id"], par["id"]]))
                self.arestas[chave] = self.arestas.get(chave, 0) + 1
                j["cruzamentos"] += 1
                par["cruzamentos"] += 1
                j["ultimo_par"], par["ultimo_par"] = par["id"], j["id"]
                j["sozinho"] = 0
            else:
                j["sozinho"] += 1
            self.ticker.append({"card": c["id"], "pid": pid, "nome": j["personagem"]["nome"],
                                "apelido": j["apelido"], "texto": r["cena"], "tags": tags,
                                "com": com["nome"] if com else None, "t": c["t"]})
            self.ticker = self.ticker[-30:]
            self.registrar("cena", pid=pid, card=c["id"], ctx={k: v for k, v in ctx.items() if k != "canone"},
                           saida=r, tags=tags, info=info)
            if j["final_pendente"]:
                self.iniciar_final(j)

    def reagir(self, j, card_id, r):
        if r not in conteudo.REACOES:
            return "reação inválida"
        with self.lock:
            c = next((c for c in j["feed"] if c["id"] == card_id), None)
            if not c:
                return "card não existe"
            c["reacao"] = r
            self.mexeu(j)
            self.registrar("reacao", pid=j["id"], card=card_id, r=r, card_tipo=c["tipo"], tags=c.get("tags", []))

    def escolher(self, j, card_id, opcao=None, texto=None):
        with self.lock:
            if self.fase != "jogo":
                return "o jogo não está aberto"
            if j["gerando"]:
                return None
            c = next((c for c in j["feed"] if c["id"] == card_id and c["tipo"] == "cena"), None)
            if not c or c["escolha"]:
                return "essa cena já foi decidida"
            if texto:
                escolha = {"texto": re.sub(r"\s+", " ", texto).strip()[:120], "escrita": True}
            elif opcao is not None and 0 <= opcao < len(c["opcoes"]):
                escolha = {"texto": c["opcoes"][opcao], "escrita": False}
            else:
                return "escolha inválida"
            c["escolha"] = escolha
            self.registrar("escolha", pid=j["id"], card=card_id, **escolha)
            self.iniciar_cena(j, escolha)

    def tentar_de_novo(self, j):
        with self.lock:
            if j["gerando"]:
                return
            if not j["personagem"]:
                j["erro"] = None
                self.mexeu(j)
                return
            tipo, escolha = j["pendente"] or ("cena", None)
            if tipo == "final":
                self.iniciar_final(j)
            else:
                self.iniciar_cena(j, escolha)

    # ------------------------------------------------------------------ eventos
    def disparar_evento(self, idx=None, texto=None, auto=False):
        with self.lock:
            if self.fase != "jogo" or not self.canone:
                return "só durante o jogo"
            usados = {e["idx"] for e in self.eventos if e["idx"] is not None}
            if texto:
                texto, idx = texto.strip()[:200], None
            else:
                if idx is None:
                    livres = [i for i in range(len(self.canone["eventos"])) if i not in usados]
                    if not livres:
                        return "acabaram os eventos"
                    idx = livres[0]
                if idx in usados or not (0 <= idx < len(self.canone["eventos"])):
                    return "evento inválido"
                texto = self.canone["eventos"][idx]
            ev = {"n": len(self.eventos) + 1, "idx": idx, "texto": texto, "t": agora(), "auto": auto}
            self.eventos.append(ev)
            for j in self.jogadores.values():
                if j["personagem"]:
                    self.card(j, "evento", texto=texto, tags=["evento_card"])
                    j["evento"] = texto
            self.registrar("evento", **ev)

    # ------------------------------------------------------------------ final
    def ir_para_final(self):
        with self.lock:
            if self.fase != "jogo":
                return "só a partir do jogo"
            self.fase = "final"
            for j in self.jogadores.values():
                if j["personagem"]:
                    if j["gerando"]:
                        j["final_pendente"] = True
                    else:
                        self.iniciar_final(j)
                self.mexeu(j)
            self.registrar("fase", fase="final")

    def iniciar_final(self, j):
        if j["final_feito"] or (j["gerando"] and not j["final_pendente"]):
            return
        ctx = {"canone": self.canone, "personagem": dict(j["personagem"]), "historico": j["historico"][-8:]}
        j["gerando"], j["erro"], j["final_pendente"] = True, None, False
        j["pendente"] = ("final", None)
        self.mexeu(j)
        threading.Thread(target=self._final, args=(j["id"], ctx), daemon=True).start()

    def _final(self, pid, ctx):
        try:
            r, info = motor.gerar_final(ctx)
        except Exception as e:
            with self.lock:
                j = self.jogadores[pid]
                j["gerando"], j["erro"] = False, "O final engasgou."
                self.mexeu(j)
                self.registrar("final_falhou", pid=pid, erro=str(e))
            return
        with self.lock:
            j = self.jogadores[pid]
            self.card(j, "final", texto=r["cena"], titulo=r["titulo"], tags=["final"])
            j["gerando"], j["pendente"], j["final_feito"] = False, None, True
            self.registrar("final", pid=pid, saida=r, info=info)

    def responder_final(self, j, qid, oid):
        with self.lock:
            q = next((q for q in conteudo.FINAIS if q["id"] == qid), None)
            if not q or oid not in {o["id"] for o in q["opcoes"]}:
                return "resposta inválida"
            j["finais"][qid] = oid
            self.mexeu(j)
            self.registrar("resposta_final", pid=j["id"], q=qid, o=oid)

    def encerrar(self):
        with self.lock:
            if self.fase not in ("final", "jogo"):
                return "só depois do jogo"
            self.fase = "fim"
            for j in self.jogadores.values():
                self.mexeu(j)
            ctx = {
                "canone": self.canone,
                "jogadores": [{"nome": j["personagem"]["nome"], "papel": j["personagem"]["papel"],
                               "resumos": j["historico"]} for j in self.jogadores.values() if j["personagem"]],
                "eventos": [e["texto"] for e in self.eventos],
                "cruzamentos": [(self.jogadores[a]["personagem"]["nome"], self.jogadores[b]["personagem"]["nome"])
                                for a, b in (k.split("|") for k in self.arestas)],
            }
            self.cronica = {"gerando": True}
            self.registrar("fase", fase="fim")
        threading.Thread(target=self._cronica, args=(ctx,), daemon=True).start()

    def _cronica(self, ctx):
        try:
            r, info = motor.gerar_cronica(ctx)
            with self.lock:
                self.cronica = r
                self.registrar("cronica", saida=r, info=info)
        except Exception as e:
            with self.lock:
                self.cronica = {"erro": str(e)}
                self.registrar("cronica_falhou", erro=str(e))
        self.salvar()

    def salvar(self):
        with self.lock:
            dump = self.exportar()
        (DADOS / f"sessao-{self.id}-estado.json").write_text(
            json.dumps(dump, ensure_ascii=False, indent=1), encoding="utf-8")

    # ------------------------------------------------------------------ leituras
    def leis_com_autoria(self, pid=None):
        contribs = self.contribuicoes()
        nomes = {p: self.jogadores[p]["apelido"] for p in self.jogadores}
        out = []
        for l in self.canone["leis"]:
            autores = []
            for f in l["fontes"]:
                for p in contribs.get(f, ("", []))[1]:
                    if p not in autores:
                        autores.append(p)
            frases = [f for f in l["fontes"] if f.startswith("F")]
            out.append({"texto": l["texto"], "autores": [nomes.get(p, "?") for p in autores],
                        "n_autores": len(autores), "meu": pid in autores, "tem_frase": bool(frases)})
        return out

    def estado_jogador(self, j, v_cliente):
        with self.lock:
            j["visto"] = agora()
            e = {"fase": self.fase, "n": len(self.jogadores), "v": j["v"],
                 "eu": {"apelido": j["apelido"], "personagem": j["personagem"],
                        "respostas": j["respostas"], "frase": j["frase"], "finais": j["finais"],
                        "gerando": j["gerando"], "erro": j["erro"]},
                 "erro_global": self.erro_global}
            if self.fase == "fundacao":
                e["perguntas"] = self.perguntas
                e["prontos"] = sum(1 for x in self.jogadores.values()
                                   if len(x["respostas"]) == len(self.perguntas) and x["frase"] is not None)
            if self.canone:
                e["canone"] = {"nome": self.canone["nome"], "frase": self.canone["frase"],
                               "leis": self.leis_com_autoria(j["id"]), "lugares": self.canone["lugares"]}
                if not j["personagem"]:
                    e["ofertas"] = self.ofertas_vivas(j)
            if self.fase in ("final", "fim"):
                e["finais"] = conteudo.FINAIS
            if self.fase == "fim":
                e["meus_numeros"] = self.numeros_do_jogador(j)
            if v_cliente != j["v"]:
                e["feed"] = j["feed"]
            return e

    def numeros_do_jogador(self, j):
        cenas = [c for c in j["feed"] if c["tipo"] == "cena"]
        pares = set()
        for c in j["feed"]:
            if c.get("com"):
                pares.add(f"{c['com']['nome']} ({c['com']['apelido']})")
            if c.get("de"):
                pares.add(f"{c['de']['nome']} ({c['de']['apelido']})")
        return {"cenas": len(cenas), "fogo": sum(1 for c in j["feed"] if c["reacao"] == "fogo"),
                "cruzou_com": sorted(pares)}

    def estatisticas(self):
        tipos = ["solo", "cruzamento", "recebido", "evento"]
        por = {t: {"fogo": 0, "ok": 0, "sono": 0, "n": 0, "cards": 0} for t in tipos + ["botao", "escrita", "primeira", "final"]}
        n_cenas = n_escolhas = n_escritas = 0
        for j in self.jogadores.values():
            for c in j["feed"]:
                cats = []
                tags = c.get("tags", [])
                if c["tipo"] == "cena":
                    n_cenas += 1
                    if "primeira" in tags:
                        cats.append("primeira")
                    else:
                        for t in ("solo", "cruzamento", "evento", "botao", "escrita"):
                            if t in tags:
                                cats.append(t)
                    if c.get("escolha"):
                        n_escolhas += 1
                        n_escritas += 1 if c["escolha"]["escrita"] else 0
                elif c["tipo"] == "eco":
                    cats.append("recebido")
                elif c["tipo"] == "final":
                    cats.append("final")
                for t in cats:
                    por[t]["cards"] += 1
                    if c["reacao"]:
                        por[t][c["reacao"]] += 1
                        por[t]["n"] += 1
        return {"cenas": n_cenas, "escolhas": n_escolhas, "escritas": n_escritas,
                "cruzamentos": sum(self.arestas.values()), "por_tipo": por}

    def estado_painel(self):
        with self.lock:
            t = agora()
            jog = [{"pid": j["id"], "apelido": j["apelido"],
                    "nome": (j["personagem"] or {}).get("nome"), "papel": (j["personagem"] or {}).get("papel"),
                    "cenas": sum(1 for c in j["feed"] if c["tipo"] == "cena"),
                    "cruzamentos": j["cruzamentos"], "gerando": j["gerando"],
                    "ativo": t - j["visto"] < ATIVO_SEG,
                    "pronto": len(j["respostas"]) == len(self.perguntas) and j["frase"] is not None,
                    "final": len(j["finais"])}
                   for j in (self.jogadores[p] for p in self.ordem)]
            e = {"fase": self.fase, "url": URL_PUBLICA["url"], "n": len(self.jogadores), "jogadores": jog,
                 "erro_global": self.erro_global, "ensaio": motor.ENSAIO,
                 "intervalo_evento": INTERVALO_EVENTO["seg"],
                 "modelo_cena": motor.MODELO_CENA, "modelos_reserva": MODELOS_RESERVA,
                 "falhas_recentes": sum(1 for x in self.jogadores.values() if x["erro"]),
                 "t_jogo": self.t_jogo, "agora": t, "sessao": self.id}
            nomes = {p: self.jogadores[p]["apelido"] for p in self.jogadores}
            e["perguntas"] = [{"id": p["id"], "titulo": p["titulo"],
                               "opcoes": [{"id": o["id"], "texto": o["texto"], "votos": len(self.votos.get(o["id"], []))}
                                          for o in p["opcoes"]]} for p in self.perguntas]
            e["frases"] = [{"id": f["id"], "texto": f["texto"], "apelido": nomes.get(f["pid"], "?")} for f in self.frases]
            if self.fase == "forjando":
                e["forjando_seg"] = round(t - (self.forjando_desde or t))
                e["n_contribuicoes"] = len(self.contribuicoes())
            if self.canone:
                e["canone"] = {"nome": self.canone["nome"], "frase": self.canone["frase"],
                               "leis": self.leis_com_autoria(), "lugares": self.canone["lugares"],
                               "eventos": self.canone["eventos"]}
                e["cobertura"] = self.cobertura
                e["eventos_usados"] = [ev["idx"] for ev in self.eventos if ev["idx"] is not None]
            e["eventos"] = [{"n": ev["n"], "texto": ev["texto"], "auto": ev["auto"]} for ev in self.eventos]
            e["ticker"] = self.ticker[-10:]
            e["arestas"] = [{"a": a, "b": b, "n": n} for a, b, n in
                            ((k.split("|")[0], k.split("|")[1], n) for k, n in self.arestas.items())]
            e["stats"] = self.estatisticas()
            fin = {q["id"]: {o["id"]: 0 for o in q["opcoes"]} for q in conteudo.FINAIS}
            for j in self.jogadores.values():
                for q, o in j["finais"].items():
                    fin[q][o] += 1
            e["finais"] = {"perguntas": conteudo.FINAIS, "contagem": fin,
                           "responderam": sum(1 for j in self.jogadores.values() if len(j["finais"]) == len(conteudo.FINAIS))}
            e["cronica"] = self.cronica
            return e

    def exportar(self):
        with self.lock:
            return {"sessao": self.id, "fase": self.fase, "perguntas": self.perguntas,
                    "votos": self.votos, "frases": self.frases, "canone": self.canone,
                    "cobertura": self.cobertura, "eventos": self.eventos, "arestas": self.arestas,
                    "cronica": self.cronica, "estatisticas": self.estatisticas(),
                    "jogadores": {p: {k: v for k, v in j.items() if k not in ("pendente",)}
                                  for p, j in self.jogadores.items()},
                    "modelos": {"cena": motor.MODELO_CENA, "canone": motor.MODELO_CANONE},
                    "ensaio": motor.ENSAIO}


SESSAO = {"s": None}


def sessao():
    return SESSAO["s"]


# ============================================================================ HTTP

class Handler(BaseHTTPRequestHandler):
    server_version = "Forja/1.0"

    def log_message(self, fmt, *args):
        pass  # silencioso: o console fica para o que importa

    def _json(self, obj, code=200):
        corpo = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def _arquivo(self, nome, tipo="text/html; charset=utf-8"):
        caminho = WEB / nome
        if not caminho.exists():
            return self._json({"erro": "não encontrado"}, 404)
        corpo = caminho.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def _corpo(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n > 20000:
            return {}
        try:
            return json.loads(self.rfile.read(n).decode("utf-8") or "{}")
        except Exception:
            return {}

    def _admin_ok(self, q, corpo=None):
        chave = self.headers.get("X-Chave") or (q.get("chave") or [None])[0] or (corpo or {}).get("chave")
        return chave == CHAVE

    def do_GET(self):
        self._seguro(self._get)

    def do_POST(self):
        self._seguro(self._post)

    def _seguro(self, f):
        try:
            f()
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass
        except Exception as e:
            import traceback
            traceback.print_exc()
            try:
                self._json({"ok": False, "erro": f"erro interno: {type(e).__name__}"}, 500)
            except Exception:
                pass

    def _get(self):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        s = sessao()
        if u.path in ("/", "/index.html", "/jogo"):
            return self._arquivo("jogo.html")
        if u.path == "/painel":
            return self._arquivo("painel.html")
        if u.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        if u.path == "/api/estado":
            pid = (q.get("pid") or [""])[0]
            j = s.jogadores.get(pid)
            if not j:
                return self._json({"erro": "desconhecido", "fase": s.fase}, 404)
            try:
                v = int((q.get("v") or ["0"])[0])
            except ValueError:
                v = 0
            return self._json(s.estado_jogador(j, v))
        if u.path == "/api/painel":
            if not self._admin_ok(q):
                return self._json({"erro": "chave"}, 403)
            return self._json(s.estado_painel())
        if u.path == "/api/admin/exportar":
            if not self._admin_ok(q):
                return self._json({"erro": "chave"}, 403)
            return self._json(s.exportar())
        return self._json({"erro": "não encontrado"}, 404)

    def _post(self):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        corpo = self._corpo()
        s = sessao()

        if u.path == "/api/entrar":
            pid, apelido = s.entrar(corpo.get("apelido", ""))
            return self._json({"pid": pid, "apelido": apelido})

        if u.path.startswith("/api/admin/"):
            if not self._admin_ok(q, corpo):
                return self._json({"erro": "chave"}, 403)
            acao = u.path.rsplit("/", 1)[-1]
            erro = None
            if acao == "fase":
                f = corpo.get("fase")
                if f == "fundacao":
                    with s.lock:
                        if s.fase == "espera":
                            s.fase = "fundacao"
                            s.registrar("fase", fase="fundacao")
                        else:
                            erro = "a fundação só abre a partir da espera"
                elif f == "forjar":
                    erro = s.forjar()
                elif f == "final":
                    erro = s.ir_para_final()
                elif f == "fim":
                    erro = s.encerrar()
                else:
                    erro = "fase desconhecida"
            elif acao == "evento":
                erro = s.disparar_evento(idx=corpo.get("idx"), texto=corpo.get("texto"))
            elif acao == "intervalo":
                INTERVALO_EVENTO["seg"] = max(0, int(corpo.get("seg", 0)))
            elif acao == "modelo":
                novo = str(corpo.get("cena", "")).strip()
                if novo:
                    motor.MODELO_CENA = novo
                    s.registrar("modelo", cena=novo)
                    print(f"  modelo das cenas agora: {novo}")
            elif acao == "reiniciar":
                s.salvar()
                SESSAO["s"] = Sessao()
                print(f"\n  nova sessão: {SESSAO['s'].id}")
            else:
                erro = "ação desconhecida"
            return self._json({"ok": not erro, "erro": erro})

        j = s.jogadores.get(corpo.get("pid", ""))
        if not j:
            return self._json({"erro": "desconhecido"}, 404)
        rotas = {
            "/api/responder": lambda: s.responder(j, corpo.get("q"), corpo.get("o")),
            "/api/frase": lambda: s.escrever_frase(j, corpo.get("texto", "")),
            "/api/personagem": lambda: s.escolher_personagem(j, idx=corpo.get("idx"), texto=corpo.get("texto")),
            "/api/reagir": lambda: s.reagir(j, corpo.get("card"), corpo.get("r")),
            "/api/escolher": lambda: s.escolher(j, corpo.get("card"), opcao=corpo.get("opcao"), texto=corpo.get("texto")),
            "/api/tentar": lambda: s.tentar_de_novo(j),
            "/api/final": lambda: s.responder_final(j, corpo.get("q"), corpo.get("o")),
        }
        if u.path not in rotas:
            return self._json({"erro": "não encontrado"}, 404)
        erro = rotas[u.path]()
        return self._json({"ok": not erro, "erro": erro})


# ============================================================================ túnel e teste

def _cloudflared():
    """O cloudflared instalado no sistema; se não houver, um executável deixado nesta pasta."""
    return shutil.which("cloudflared") or str(AQUI / ("cloudflared.exe" if os.name == "nt" else "cloudflared"))


def abrir_tunel(porta):
    try:
        proc = subprocess.Popen([_cloudflared(), "tunnel", "--no-autoupdate", "--url", f"http://localhost:{porta}"],
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                encoding="utf-8", errors="replace")
    except FileNotFoundError:
        print("  !! cloudflared não encontrado; seguindo só com o endereço local")
        return None

    def ler():
        for linha in proc.stdout:
            m = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", linha)
            if m and not URL_PUBLICA["url"]:
                URL_PUBLICA["url"] = m.group(0)
                print(f"\n  >>> LINK PARA A TURMA: {m.group(0)}\n")
    threading.Thread(target=ler, daemon=True).start()
    return proc


def testar():
    """Uma rodada real e curta: cânone a partir de votos falsos, um personagem, duas cenas com cruzamento."""
    if not motor.chave_api():
        print("Sem chave: defina OPENROUTER_API_KEY ou crie o arquivo .chave_openrouter nesta pasta.")
        return 1
    perguntas = conteudo.sortear_perguntas(semente=7)
    votos = {}
    for p in perguntas:
        votos[p["opcoes"][0]["id"]] = ["a", "b", "c"]
        votos[p["opcoes"][1]["id"]] = ["d"]
    frases = [{"id": "F1", "texto": "Os gatos sabem quando alguém vai mentir."}]
    print(f"modelos: cânone={motor.MODELO_CANONE}  cena={motor.MODELO_CENA}\n")
    t = time.time()
    c, info = motor.gerar_canone(perguntas, votos, frases, 6)
    print(f"--- CÂNONE ({time.time() - t:.1f}s, {info})")
    print(json.dumps(c, ensure_ascii=False, indent=1))
    citadas = {f for l in c["leis"] for f in l["fontes"]}
    esperadas = set(votos) | {"F1"}
    print(f"\ncobertura: {len(esperadas & citadas)}/{len(esperadas)}  faltando: {sorted(esperadas - citadas)}")
    a, b = c["personagens"][0], c["personagens"][1]
    t = time.time()
    r1, info = motor.gerar_cena({"canone": c, "personagem": a, "historico": [], "escolha": None,
                                 "ecos": [], "evento": None, "encontro": None})
    print(f"\n--- CENA 1 de {a['nome']} ({time.time() - t:.1f}s, {info})\n{r1['cena']}\n{r1['opcoes']}")
    t = time.time()
    r2, info = motor.gerar_cena({"canone": c, "personagem": a, "historico": [r1["resumo"]],
                                 "escolha": r1["opcoes"][0], "ecos": [], "evento": c["eventos"][0],
                                 "encontro": {"pid": "x", "nome": b["nome"], "papel": b["papel"],
                                              "situacao": f"{b['nome']} procura {b['desejo']}"}})
    print(f"\n--- CENA 2, com evento e cruzamento com {b['nome']} ({time.time() - t:.1f}s)\n{r2['cena']}\n"
          f"{r2['opcoes']}\neco para {b['nome']}: {r2['eco']}")
    return 0


# ============================================================================ main

def main():
    ap = argparse.ArgumentParser(description="Forja — servidor do experimento")
    ap.add_argument("--porta", type=int, default=8787)
    ap.add_argument("--tunel", action="store_true", help="abre um link público com cloudflared")
    ap.add_argument("--ensaio", action="store_true", help="sem modelo de linguagem (textos falsos)")
    ap.add_argument("--testar", action="store_true", help="faz uma chamada real e sai")
    ap.add_argument("--lan", action="store_true", help="aceita conexões da rede local")
    ap.add_argument("--intervalo-evento", type=int, default=240,
                    help="segundos entre eventos automáticos (0 desliga)")
    args = ap.parse_args()

    if args.testar:
        sys.exit(testar())

    motor.ENSAIO = args.ensaio
    if not args.ensaio and not motor.chave_api():
        print("!! Sem chave: defina OPENROUTER_API_KEY ou crie .chave_openrouter nesta pasta. Use --ensaio para testar sem modelo.")
        sys.exit(1)
    INTERVALO_EVENTO["seg"] = args.intervalo_evento

    SESSAO["s"] = Sessao()
    threading.Thread(target=lambda: _relogio_loop(), daemon=True).start()

    host = "0.0.0.0" if args.lan else "127.0.0.1"
    srv = ThreadingHTTPServer((host, args.porta), Handler)
    srv.daemon_threads = True
    print("=" * 64)
    print(f"  FORJA  ·  sessão {SESSAO['s'].id}  ·  {'ENSAIO (sem modelo)' if args.ensaio else 'modelo: ' + motor.MODELO_CENA}")
    print(f"  painel (só seu):  http://localhost:{args.porta}/painel?chave={CHAVE}")
    print(f"  jogo (local):     http://localhost:{args.porta}/")
    print("=" * 64)
    proc = abrir_tunel(args.porta) if args.tunel else None
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n  encerrando; salvando o estado…")
        sessao().salvar()
    finally:
        if proc:
            proc.terminate()


def _relogio_loop():
    # o relógio sobrevive a "reiniciar": sempre olha a sessão atual
    ultimo_salvo = agora()
    while True:
        time.sleep(3)
        s = sessao()
        if agora() - ultimo_salvo > 30 and s.fase != "espera":
            try:
                s.salvar()
            except Exception as e:
                print("salvar:", e)
            ultimo_salvo = agora()
        try:
            with s.lock:
                if s.fase != "jogo" or not INTERVALO_EVENTO["seg"] or not s.canone:
                    continue
                autos = sum(1 for e in s.eventos if e["auto"])
                ultimo = s.eventos[-1]["t"] if s.eventos else s.t_jogo
                if autos < AUTO_EVENTOS_MAX and agora() - ultimo >= INTERVALO_EVENTO["seg"]:
                    s.disparar_evento(auto=True)
        except Exception as e:
            print("relógio:", e)


if __name__ == "__main__":
    main()
