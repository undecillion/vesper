"""Robôs que jogam a Forja, para ensaiar a sessão sem turma.

    python simular.py --n 14 --chave XYZ --conduzir      # robôs + condução automática das fases
    python simular.py --n 5                               # só robôs; você conduz pelo painel

Funciona contra o servidor em --ensaio (rápido, de graça) ou de verdade (gasta crédito).
"""
import argparse
import json
import random
import threading
import time
import urllib.request

FRASES = [
    "Os gatos sabem quando alguém vai mentir.",
    "Ninguém aqui lembra o próprio aniversário.",
    "Toda ponte cobra um segredo para ser atravessada.",
    "O mar devolve tudo o que leva, mas trocado.",
    "As crianças nascem já sabendo nadar.",
    "Chover é sinal de que alguém morreu feliz.",
    "Quem dorme no telhado ouve os mortos votarem.",
]
LIVRES = ["Fugir pelos telhados", "Contar a verdade para todos", "Esconder o mapa no sapato",
          "Desafiar a lei em voz alta", "Oferecer a última semente"]
NOMES = ["Ana", "Bia", "Caio", "Duda", "Edu", "Fê", "Gabi", "Hugo", "Iara", "João", "Kai", "Lia",
         "Mel", "Nico", "Otto", "Pri", "Rui", "Sami", "Téo", "Vivi", "Yuri", "Zé", "Lara", "Davi"]


def req(base, caminho, corpo=None, chave=None):
    dados = json.dumps(corpo).encode() if corpo is not None else None
    r = urllib.request.Request(base + caminho, data=dados, method="POST" if dados else "GET",
                               headers={"Content-Type": "application/json", **({"X-Chave": chave} if chave else {})})
    with urllib.request.urlopen(r, timeout=30) as resp:
        return json.loads(resp.read().decode())


class Robo(threading.Thread):
    def __init__(self, base, nome, ritmo):
        super().__init__(daemon=True)
        self.base, self.nome, self.ritmo = base, nome, ritmo
        self.pid, self.v, self.feed = None, -1, []
        self.parar = False
        self.erros = 0

    def esperar(self, a=0.4, b=1.6):
        time.sleep(random.uniform(a, b) * self.ritmo)

    def post(self, caminho, **corpo):
        return req(self.base, caminho, {"pid": self.pid, **corpo})

    def run(self):
        self.pid = req(self.base, "/api/entrar", {"apelido": self.nome})["pid"]
        while not self.parar:
            try:
                e = req(self.base, f"/api/estado?pid={self.pid}&v={self.v}")
                if "feed" in e:
                    self.feed, self.v = e["feed"], e["v"]
                self.agir(e)
            except Exception as ex:
                self.erros += 1
                if self.erros < 5:
                    print(f"  [{self.nome}] erro: {ex}")
            self.esperar(0.6, 1.4)

    def agir(self, e):
        eu, fase = e["eu"], e["fase"]
        if fase == "fundacao":
            for p in e["perguntas"]:
                if p["id"] not in eu["respostas"]:
                    # opções com pesos desiguais, para haver maioria e minorias
                    o = random.choices(p["opcoes"], weights=[5, 3, 2, 1])[0]
                    self.post("/api/responder", q=p["id"], o=o["id"])
                    return
            if eu["frase"] is None:
                self.post("/api/frase", texto=random.choice(FRASES) if random.random() < 0.6 else "")
            return
        if fase in ("jogo", "final", "fim") and e.get("canone"):
            if not eu["personagem"]:
                if eu["gerando"]:
                    return
                if random.random() < 0.15:
                    self.post("/api/personagem", texto="uma ladra de sombras com medo de água")
                elif e.get("ofertas"):
                    self.post("/api/personagem", idx=random.choice(e["ofertas"])["idx"])
                return
            if eu["erro"] and not eu["gerando"]:
                self.post("/api/tentar")
                return
            for c in self.feed:  # reage a ecos e eventos às vezes
                if c["tipo"] in ("eco", "evento", "final") and not c["reacao"] and random.random() < 0.6:
                    self.post("/api/reagir", card=c["id"],
                              r=random.choices(["fogo", "ok", "sono"], weights=[5, 3, 1])[0])
                    c["reacao"] = "x"
                    return
            if fase == "jogo" and not eu["gerando"]:
                atual = next((c for c in reversed(self.feed) if c["tipo"] == "cena"), None)
                if atual and not atual["escolha"]:
                    if not atual["reacao"]:
                        pesos = [6, 3, 1] if atual.get("com") else [3, 4, 2]
                        self.post("/api/reagir", card=atual["id"], r=random.choices(["fogo", "ok", "sono"], weights=pesos)[0])
                        return
                    self.esperar(1, 3)  # "lendo"
                    if random.random() < 0.15:
                        self.post("/api/escolher", card=atual["id"], texto=random.choice(LIVRES))
                    else:
                        self.post("/api/escolher", card=atual["id"], opcao=random.randrange(len(atual["opcoes"])))
            if fase in ("final", "fim"):
                for q in e.get("finais", []):
                    if q["id"] not in eu["finais"]:
                        self.post("/api/final", q=q["id"], o=random.choice(q["opcoes"])["id"])
                        return


def conduzir(base, chave, robos, segundos_jogo):
    def painel():
        return req(base, f"/api/painel?chave={chave}")

    def fase(f):
        r = req(base, "/api/admin/fase", {"fase": f}, chave)
        print(f"  -> fase {f}: {r}")

    def ate(cond, limite=180, rotulo=""):
        t = time.time()
        while time.time() - t < limite:
            p = painel()
            if cond(p):
                return p
            time.sleep(1)
        raise SystemExit(f"tempo esgotado esperando: {rotulo}")

    ate(lambda p: p["n"] >= len(robos), rotulo="robôs entrarem")
    fase("fundacao")
    ate(lambda p: all(j["pronto"] for j in p["jogadores"]), rotulo="fundação")
    t = time.time()
    fase("forjar")
    p = ate(lambda p: p["fase"] == "jogo", rotulo="forjar")
    print(f"  cânone em {time.time() - t:.1f}s: {p['canone']['nome']} · cobertura {p['cobertura']}")
    for l in p["canone"]["leis"]:
        print(f"     - {l['texto']}  [{', '.join(l['autores'][:4])}{'…' if l['n_autores'] > 4 else ''}]")
    ate(lambda p: all(j["nome"] for j in p["jogadores"]), rotulo="personagens")
    time.sleep(segundos_jogo / 3)
    print("  -> evento manual:", req(base, "/api/admin/evento", {}, chave))
    time.sleep(segundos_jogo / 3)
    print("  -> evento escrito:", req(base, "/api/admin/evento", {"texto": "Todas as portas da cidade somem ao mesmo tempo."}, chave))
    time.sleep(segundos_jogo / 3)
    fase("final")
    ate(lambda p: p["finais"]["responderam"] >= len(robos), limite=120, rotulo="respostas finais")
    fase("fim")
    p = ate(lambda p: p["cronica"] and not p["cronica"].get("gerando"), rotulo="crônica")
    print(f"\n  CRÔNICA: {p['cronica'].get('titulo')}\n  {p['cronica'].get('texto') or p['cronica']}\n")
    st = p["stats"]
    print(f"  cenas {st['cenas']} · cruzamentos {st['cruzamentos']} · escolhas {st['escolhas']} (escritas {st['escritas']})")
    for k, d in st["por_tipo"].items():
        if d["cards"]:
            pct = f"{100 * d['fogo'] / d['n']:.0f}% 🔥" if d["n"] else "—"
            print(f"     {k:11s} cards {d['cards']:3d} · reações {d['n']:3d} · {pct}")
    sem_cruzar = [j["apelido"] for j in p["jogadores"] if j["nome"] and j["cruzamentos"] == 0]
    print(f"  quem não cruzou com ninguém: {sem_cruzar or 'todos cruzaram'}")
    print(f"  respostas finais: {json.dumps(p['finais']['contagem'], ensure_ascii=False)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:8787")
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--chave")
    ap.add_argument("--conduzir", action="store_true")
    ap.add_argument("--ritmo", type=float, default=1.0, help="multiplica as pausas dos robôs")
    ap.add_argument("--segundos-jogo", type=int, default=45)
    a = ap.parse_args()
    robos = [Robo(a.url, NOMES[i % len(NOMES)] + ("" if i < len(NOMES) else str(i)), a.ritmo) for i in range(a.n)]
    for r in robos:
        r.start()
        time.sleep(0.05)
    if a.conduzir:
        if not a.chave:
            raise SystemExit("--conduzir precisa de --chave")
        conduzir(a.url, a.chave, robos, a.segundos_jogo)
        for r in robos:
            r.parar = True
        print(f"  erros de robô: {sum(r.erros for r in robos)}")
    else:
        print("robôs jogando; Ctrl+C para parar")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
