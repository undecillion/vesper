// Joga uma partida inteira de Vésper sem navegador, com o MESMO motor da página (o <script id="motor">
// de index.html), e opcionalmente embute a partida no index.html como demonstração.
//
//   node ferramentas/gravar_demo.mjs --ensaio                       # testa o fluxo, sem modelo
//   node ferramentas/gravar_demo.mjs --chave-arquivo CAMINHO        # partida real (a chave nunca é impressa)
//        [--humanos "Mirela"] [--modelo anthropic/claude-sonnet-5.5]
//        [--saida partida.json] [--embutir]
//
// A chave também pode vir da variável OPENROUTER_API_KEY.
import { readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const AQUI = dirname(fileURLToPath(import.meta.url));
const INDEX = join(AQUI, "..", "index.html");

const args = process.argv.slice(2);
const arg = (nome, padrao) => { const i = args.indexOf(nome); return i >= 0 ? args[i + 1] : padrao; };
const tem = nome => args.includes(nome);

const html = readFileSync(INDEX, "utf8");
const codigo = html.match(/<script id="motor">([\s\S]*?)<\/script>/)[1];
const mod = { exports: {} };
new Function("module", codigo)(mod);
const Motor = mod.exports;

const ensaio = tem("--ensaio");
let chave = process.env.OPENROUTER_API_KEY || null;
if (arg("--chave-arquivo")) chave = readFileSync(arg("--chave-arquivo"), "utf8").replace(/^﻿/, "").trim();
if (!ensaio && !chave) { console.error("sem chave: use --chave-arquivo, OPENROUTER_API_KEY ou --ensaio"); process.exit(2); }

const humanos = arg("--humanos", "Mirela").split(",").map(s => s.trim()).filter(Boolean);
for (const h of humanos) if (!Motor.personagem(h)) { console.error("personagem desconhecido: " + h); process.exit(2); }
const cfg = { chave, modelo: ensaio ? "ensaio" : arg("--modelo", Motor.MODELOS[0].id), ensaio };

const E = Motor.novoEstado(humanos, cfg.modelo);
let custo = 0;
const t0 = Date.now();
for (let n = 0; n < Motor.N_RODADAS; n++) {
  const r = await Motor.gerarRodada(E, cfg);
  Motor.aplicarRodada(E, r);
  // política de escolha: gira os tipos entre rodadas e jogadores, para a demonstração mostrar os três
  humanos.forEach((h, j) => {
    const ops = r.cenas[h].opcoes;
    const o = ops[(n + j) % ops.length];
    r.escolhas[h] = { texto: o.texto, tipo: o.tipo, t: new Date().toISOString() };
  });
  custo += (r.info && r.info.custo) || 0;
  const juntos = humanos.map(h => `${h}@${r.lugares[h]}`).join(" | ");
  console.log(`rodada ${r.n} ${r.titulo}: ${r.info.segundos ?? 0}s, ${r.info.tokens_out ?? "-"} tokens de saída — ${juntos}`);
}
const d = await Motor.gerarDesfecho(E, cfg);
E.destinos = d.destinos; E.cronica = d.cronica; E.info_desfecho = d.info;
custo += (d.info && d.info.custo) || 0;
console.log(`desfecho: ${d.info.segundos ?? 0}s · total ${((Date.now() - t0) / 1000).toFixed(0)}s${custo ? ` · custo US$ ${custo.toFixed(4)}` : ""}`);

const saida = arg("--saida");
if (saida) { writeFileSync(saida, JSON.stringify(E, null, 2)); console.log("partida salva em " + saida); }
if (tem("--embutir")) {
  const json = JSON.stringify(E).replace(/<\//g, "<\\/");
  const novo = html.replace(/(<script id="demo" type="application\/json">)[\s\S]*?(<\/script>)/, (_, a, b) => a + json + b);
  writeFileSync(INDEX, novo);
  console.log("demonstração embutida em index.html");
}
