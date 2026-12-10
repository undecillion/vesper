// Joga Vésper rodada a rodada pelo terminal, com o MESMO motor da página, guardando o estado num
// arquivo entre um comando e outro. Serve para uma pessoa jogar sem navegador e para gravar uma
// demonstração com escolhas de verdade (em vez da política fixa do gravar_demo.mjs).
//
//   node ferramentas/jogar.mjs novo     --estado P.json --humanos "Sol" [--modelo ID]
//   node ferramentas/jogar.mjs rodada   --estado P.json [--chave-arquivo K | --ensaio]   # escreve a próxima rodada
//   node ferramentas/jogar.mjs ver      --estado P.json                                  # mostra a rodada atual
//   node ferramentas/jogar.mjs escolher --estado P.json --nome Sol (--opcao 1..3 | --livre "texto") [--reacao fogo|ok|sono]
//   node ferramentas/jogar.mjs desfecho --estado P.json [--chave-arquivo K | --ensaio]
//   node ferramentas/jogar.mjs embutir  --estado P.json                                  # vira a demonstração do index.html
//
// Sem --chave-arquivo, a chave vem da variável OPENROUTER_API_KEY (ver .env.example). A chave nunca é impressa.
import { readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const AQUI = dirname(fileURLToPath(import.meta.url));
const INDEX = join(AQUI, "..", "index.html");
const [cmd, ...args] = process.argv.slice(2);
const arg = (nome, padrao) => { const i = args.indexOf(nome); return i >= 0 ? args[i + 1] : padrao; };
const tem = nome => args.includes(nome);
const sair = msg => { console.error(msg); process.exit(2); };

const html = readFileSync(INDEX, "utf8");
const mod = { exports: {} };
new Function("module", html.match(/<script id="motor">([\s\S]*?)<\/script>/)[1])(mod);
const M = mod.exports;

const caminho = arg("--estado") || sair("falta --estado");
const ler = () => JSON.parse(readFileSync(caminho, "utf8"));
const gravar = E => writeFileSync(caminho, JSON.stringify(E, null, 2));
const palavras = t => (t || "").trim().split(/\s+/).filter(Boolean).length;

function config(E) {
  if (tem("--ensaio")) return { chave: null, modelo: "ensaio", ensaio: true };
  const k = arg("--chave-arquivo");
  const chave = k ? readFileSync(k, "utf8").replace(/^﻿/, "").trim() : (process.env.OPENROUTER_API_KEY || "").trim();
  if (!chave) sair("sem chave: use --chave-arquivo CAMINHO, a variável OPENROUTER_API_KEY ou --ensaio");
  return { chave, modelo: E.modelo, ensaio: false };
}

function mostrar(E) {
  const r = E.historia[E.historia.length - 1];
  if (!r) return console.log("(nenhuma rodada ainda)");
  console.log(`\n=== RODADA ${r.n}/${M.N_RODADAS} · ${r.titulo}${r.evento ? " · EVENTO: " + r.evento : ""}`);
  console.log(`manchete: ${r.manchete}`);
  console.log("onde cada um está:");
  const porLugar = {};
  Object.entries(r.lugares).forEach(([n, l]) => (porLugar[l] = porLugar[l] || []).push(n + (E.humanos.includes(n) ? "*" : "")));
  Object.entries(porLugar).forEach(([l, ns]) => console.log(`  ${l}: ${ns.join(", ")}`));
  console.log("o resto da cidade:");
  Object.entries(r.cidade).forEach(([n, t]) => console.log(`  ${n}: ${t}`));
  if (r.fatos && r.fatos.length) console.log("fatos novos:\n  - " + r.fatos.join("\n  - "));
  E.humanos.forEach(h => {
    const c = r.cenas[h];
    console.log(`\n--- cena de ${h} (${palavras(c.texto)} palavras) · com: ${M.quemCom(E, h, r.lugares).join(", ") || "ninguém"}`);
    console.log(c.texto);
    c.opcoes.forEach((o, i) => console.log(`  [${i + 1}] (${o.tipo}) ${o.texto}`));
    const e = r.escolhas[h];
    if (e) console.log(`  -> escolhido: (${e.tipo}) ${e.texto}${r.reacoes[h] ? " · reação " + r.reacoes[h] : ""}`);
  });
  if (r.info) console.log(`\n(${r.info.segundos ?? 0}s · ${r.info.tokens_in ?? "-"} tokens in · ${r.info.tokens_out ?? "-"} out${typeof r.info.custo === "number" ? ` · US$ ${r.info.custo.toFixed(4)}` : ""})`);
}

if (cmd === "novo") {
  const humanos = (arg("--humanos") || sair("falta --humanos")).split(",").map(s => s.trim()).filter(Boolean);
  for (const h of humanos) if (!M.personagem(h)) sair("personagem desconhecido: " + h);
  const E = M.novoEstado(humanos, arg("--modelo", M.MODELOS[0].id));
  gravar(E);
  console.log(`partida nova: ${humanos.join(", ")} · ${E.modelo} · ${caminho}`);
} else if (cmd === "rodada") {
  const E = ler();
  const ult = E.historia[E.historia.length - 1];
  if (E.historia.length >= M.N_RODADAS) sair("as seis rodadas já foram escritas; use desfecho");
  if (ult) { const falta = E.humanos.filter(h => !ult.escolhas[h]); if (falta.length) sair("falta escolher: " + falta.join(", ")); }
  const r = await M.gerarRodada(E, config(E));
  M.aplicarRodada(E, r);
  gravar(E);
  mostrar(E);
} else if (cmd === "ver") {
  mostrar(ler());
} else if (cmd === "escolher") {
  const E = ler();
  const r = E.historia[E.historia.length - 1] || sair("nenhuma rodada ainda");
  const n = arg("--nome") || sair("falta --nome");
  if (!r.cenas[n]) sair("sem cena para " + n);
  let o;
  if (arg("--livre")) o = { texto: arg("--livre").trim().slice(0, 90), tipo: "livre" };
  else { o = r.cenas[n].opcoes[+arg("--opcao") - 1]; if (!o) sair("opção inválida"); }
  r.escolhas[n] = { texto: o.texto, tipo: o.tipo, t: new Date().toISOString() };
  if (arg("--reacao")) r.reacoes[n] = arg("--reacao");
  gravar(E);
  console.log(`${n} escolheu (${o.tipo}) ${o.texto}`);
} else if (cmd === "desfecho") {
  const E = ler();
  const ult = E.historia[E.historia.length - 1];
  if (E.historia.length < M.N_RODADAS) sair("ainda faltam rodadas");
  const falta = E.humanos.filter(h => !ult.escolhas[h]);
  if (falta.length) sair("falta escolher: " + falta.join(", "));
  const d = await M.gerarDesfecho(E, config(E));
  E.destinos = d.destinos; E.cronica = d.cronica; E.info_desfecho = d.info;
  gravar(E);
  console.log("\n=== DESTINOS");
  M.PERSONAGENS.forEach(p => { const x = E.destinos[p.nome] || {}; console.log(`\n${p.nome} — ${x.titulo} (${palavras(x.texto)} palavras)\n${x.texto}`); });
  console.log(`\n=== CRÔNICA: ${E.cronica.titulo}\n${E.cronica.texto}`);
  const custos = E.historia.map(r => r.info && r.info.custo).concat([d.info && d.info.custo]).filter(x => typeof x === "number");
  console.log(`\n(${d.info.segundos ?? 0}s${custos.length ? ` · custo total da partida US$ ${custos.reduce((a, b) => a + b, 0).toFixed(4)}` : ""})`);
} else if (cmd === "embutir") {
  const E = ler();
  if (!E.cronica) sair("a partida ainda não terminou");
  const json = JSON.stringify(E).replace(/<\//g, "<\\/");
  writeFileSync(INDEX, html.replace(/(<script id="demo" type="application\/json">)[\s\S]*?(<\/script>)/, (_, a, b) => a + json + b));
  console.log("demonstração embutida em index.html");
} else {
  sair("comandos: novo | rodada | ver | escolher | desfecho | embutir");
}
