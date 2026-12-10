// Testa o index.html de verdade num navegador sem janela, pelo protocolo de depuração (CDP), com o
// OpenRouter trocado por um falso (openrouter_falso.js). Nada sai para a rede e nenhuma chave de
// verdade é usada: as respostas falsas são as rodadas da própria partida gravada.
//
//   node --experimental-websocket ferramentas/testar_pagina.mjs [--saida PASTA]
//
// Node 20.10 ou mais novo (do 22 em diante o WebSocket já vem ligado e a opção é dispensável).
// O navegador padrão é o Edge do Windows; para outro (Chrome, Chromium), ponha o caminho do
// executável na variável NAVEGADOR. Em PASTA (padrão: uma pasta temporária) ficam o relatório, os
// prints, a partida baixada e os prompts de uma partida inteira. Sai com código 1 se algo falhar.
//
// Escrito em 10/12 por uma IA sem contexto, no teste do HANDOFF.md, que achou com ele o defeito da
// retomada (cenários B e D). Adaptado depois da correção.
import { spawn } from "node:child_process";
import { mkdirSync, writeFileSync, readFileSync, rmSync, readdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { tmpdir } from "node:os";
import { fileURLToPath, pathToFileURL } from "node:url";

if (typeof WebSocket === "undefined") {
  console.error("Este Node não tem WebSocket. Rode com: node --experimental-websocket ferramentas/testar_pagina.mjs");
  process.exit(2);
}

const AQUI = dirname(fileURLToPath(import.meta.url));
const RAIZ = join(AQUI, "..");
const iSaida = process.argv.indexOf("--saida");
const SAIDA = iSaida > 0 && process.argv[iSaida + 1] ? process.argv[iSaida + 1] : join(tmpdir(), "vesper-teste-pagina");
const NAVEGADOR = process.env.NAVEGADOR || "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe";
const PORTA = 9333;
const PERFIL = join(SAIDA, "perfil"), PRINTS = join(SAIDA, "prints"), BAIXADOS = join(SAIDA, "baixados");
const URL_JOGO = pathToFileURL(join(RAIZ, "index.html")).href;
const FALSO = readFileSync(join(AQUI, "openrouter_falso.js"), "utf8");
const sleep = ms => new Promise(ok => setTimeout(ok, ms));
for (const d of [PERFIL, PRINTS, BAIXADOS]) { rmSync(d, { recursive: true, force: true }); mkdirSync(d, { recursive: true }); }

const nav = spawn(NAVEGADOR, ["--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
  `--user-data-dir=${PERFIL}`, `--remote-debugging-port=${PORTA}`, "--window-size=520,1400", "about:blank"], { stdio: "ignore" });

let versao;
for (let i = 0; i < 100 && !versao; i++) { try { versao = await (await fetch(`http://127.0.0.1:${PORTA}/json/version`)).json(); } catch { await sleep(200); } }
if (!versao) { nav.kill(); console.error("o navegador não abriu a porta de depuração (confira NAVEGADOR)"); process.exit(2); }

const ws = new WebSocket(versao.webSocketDebuggerUrl);
await new Promise((ok, err) => { ws.onopen = ok; ws.onerror = err; });
let id = 0; const pend = new Map(); const ouvintes = [];
ws.onmessage = ev => {
  const m = JSON.parse(ev.data);
  if (m.id && pend.has(m.id)) { const p = pend.get(m.id); pend.delete(m.id); m.error ? p.err(new Error(m.error.message)) : p.ok(m.result); }
  else if (m.method) ouvintes.forEach(f => f(m));
};
const enviar = (method, params = {}, sessionId) => new Promise((ok, err) => {
  const i = ++id; pend.set(i, { ok, err });
  ws.send(JSON.stringify({ id: i, method, params, ...(sessionId ? { sessionId } : {}) }));
});

const relatorio = [];
const ok = (cond, msg) => { relatorio.push((cond ? "OK    " : "FALHA ") + msg); };
const info = msg => relatorio.push("INFO  " + msg);
const erros = [];
const downloads = [];
ouvintes.push(m => {
  if (m.method === "Runtime.exceptionThrown") erros.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
  if (m.method === "Browser.downloadProgress" && m.params.state === "completed") downloads.push(m.params);
});

await enviar("Browser.setDownloadBehavior", { behavior: "allow", downloadPath: BAIXADOS, eventsEnabled: true });
const { targetId } = await enviar("Target.createTarget", { url: "about:blank" });
const { sessionId: S } = await enviar("Target.attachToTarget", { targetId, flatten: true });
const pg = (m, p) => enviar(m, p, S);
await pg("Page.enable");
await pg("Runtime.enable");
await pg("Emulation.setDeviceMetricsOverride", { width: 520, height: 1000, deviceScaleFactor: 1, mobile: true });
await pg("Page.addScriptToEvaluateOnNewDocument", { source: FALSO });

const q = s => JSON.stringify(s);
async function ev(expr) {
  const r = await pg("Runtime.evaluate", { expression: expr, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error("JS: " + (r.exceptionDetails.exception?.description || r.exceptionDetails.text));
  return r.result.value;
}
const tela = async () => (await ev(`document.getElementById("app") ? document.getElementById("app").innerText : ""`)).toLowerCase();
async function esperar(expr, ms = 20000) {
  const t0 = Date.now();
  while (Date.now() - t0 < ms) { try { if (await ev(`!!(${expr})`)) return; } catch {} await sleep(100); }
  throw new Error("tempo esgotado esperando " + expr + "\nTELA: " + (await tela()).slice(0, 500));
}
const clicar = sel => ev(`(() => { const el = document.querySelector(${q(sel)}); if (!el) throw new Error("não achei " + ${q(sel)}); el.click(); return true; })()`);
const existe = sel => ev(`!!document.querySelector(${q(sel)})`);
const naRodada = n => `document.getElementById("vez") && document.getElementById("app").innerText.toLowerCase().includes("rodada ${n} de 6")`;
const rodadasSalvas = () => ev(`JSON.parse(localStorage.getItem("vesper.partida")).historia.length`);
async function print(nome) {
  const { cssContentSize: c } = await pg("Page.getLayoutMetrics");
  const r = await pg("Page.captureScreenshot", { format: "png", captureBeyondViewport: true, clip: { x: 0, y: 0, width: 520, height: Math.ceil(c.height), scale: 1 } });
  writeFileSync(join(PRINTS, nome + ".png"), Buffer.from(r.data, "base64"));
}
async function carregar(hash = "") {
  await pg("Page.navigate", { url: "about:blank" });
  await esperar(`location.href === "about:blank"`);
  await pg("Page.navigate", { url: URL_JOGO + hash });
  await esperar(`location.protocol === "file:" && document.readyState === "complete" && document.getElementById("app").innerText.length > 0`);
}
async function limparTudo() { await carregar(); await ev(`localStorage.clear()`); await carregar(); }
async function comecarComChave({ lembrar = false, nomes = ["Sol"] } = {}) {
  await clicar("#jogar"); await esperar(`document.getElementById("chave")`);
  await ev(`document.getElementById("chave").value = "sk-or-v1-chave-falsa-de-teste"`);
  if (lembrar) await ev(`document.getElementById("lembrar").checked = true`);
  await clicar("#seguir"); await esperar(`document.querySelector(".pcard")`);
  for (const n of nomes) await clicar(`.pcard[data-n="${n}"]`);
  await clicar("#comecar");
}
async function jogarRodada(n, { escolha = 0, livre = null, pensar = 0, reacao = null, nomes = ["Sol"], prints = null } = {}) {
  await esperar(naRodada(n));
  if (prints) await print(prints + "-noite");
  await clicar("#vez");
  for (const nome of nomes) {
    if (nomes.length > 1) { await esperar(`document.getElementById("sou")`); await clicar("#sou"); }
    await esperar(`document.querySelector(".op[data-i]") && document.getElementById("app").innerText.toLowerCase().includes("você é ${nome.toLowerCase()}")`);
    if (prints) await print(prints + "-cena-" + nome.replace(/\s/g, ""));
    if (pensar) await sleep(pensar);
    if (reacao) await clicar(`.reacoes button[data-r="${reacao}"]`);
    if (livre) { await ev(`document.querySelector("details").open = true; document.getElementById("livre").value = ${q(livre)}`); await clicar("#enviar"); }
    else await clicar(`.op[data-i="${escolha}"]`);
  }
}
const ondeEsta = async () => (await existe(".pcard")) ? "tela de escolher personagem (partida nova)"
  : (await existe("#vez")) ? "a rodada salva" : (await existe("#chave")) ? "tela da chave" : "outra tela";
// A tela da chave quando há partida em andamento: botão "Continuar a partida", sem modo ensaio nem troca de modelo.
const chaveDeRetomada = async () => (await tela()).includes("continuar a partida") && !(await existe("#ensaio")) && !(await existe("#modelo"));

async function cenario(nome, fn) {
  info(`--- ${nome}`);
  try { await fn(); } catch (e) { ok(false, `${nome}: ${e.message}`); }
}

// A. Partida inteira com uma chave colada (sem "lembrar"), uma pessoa, Sol.
await cenario("A. partida inteira com chave, Sol", async () => {
  await limparTudo();
  await print("A0-inicio");
  await comecarComChave();
  for (let n = 1; n <= 6; n++) {
    await jogarRodada(n, { escolha: (n - 1) % 3, livre: n === 3 ? "Tocar o sino ao contrário para acordar os grilos" : null,
      pensar: 700 + 150 * n, reacao: n === 1 ? "fogo" : null, prints: n === 1 || n === 6 ? "A" + n : null });
  }
  await esperar(`document.querySelector(".perg")`);
  await clicar(`.perg button[data-q="de_quem"][data-o="da cidade"]`);
  await clicar(`.perg button[data-q="contar"][data-o="mais ou menos"]`);
  await clicar(`.perg button[data-q="uma_so"][data-o="os encontros"]`);
  const t = await tela();
  ok(t.includes("para a primeira escolha") && t.includes("por escolha, na mediana"), "\"a sua noite\" mostra o tempo da primeira escolha e a mediana");
  ok(/o narrador escreveu a noite em 7 chamadas/.test(t), "rodapé: \"O narrador escreveu a noite em 7 chamadas\"");
  await print("A9-destinos");
  await clicar("#baixar");
  await esperar(`window.__mock.baixado`, 5000);
  const b = await ev(`window.__mock.baixado`);
  writeFileSync(join(SAIDA, "baixado-" + b.nome), b.texto);
  const P = JSON.parse(b.texto);
  ok(Object.keys(P.respostas).length === 3, `o .json baixado (${b.nome}) traz as 3 respostas: ${JSON.stringify(P.respostas)}`);
  ok(P.historia.length === 6 && P.historia.every(r => r.vista && r.vista.Sol && r.escolhas.Sol), "o .json traz as 6 rodadas, cada uma com a hora em que a cena apareceu e a escolha");
  ok(P.historia[2].escolhas.Sol.tipo === "livre" && P.historia[0].reacoes.Sol === "fogo", "a escolha escrita (rodada 3) e a reação (rodada 1) estão no .json");
  const ls = await ev(`({ chave: localStorage.getItem("vesper.chave"), modelo: localStorage.getItem("vesper.modelo"), partida: !!localStorage.getItem("vesper.partida") })`);
  ok(ls.chave === null && ls.partida, `sem "lembrar", a chave não fica guardada; a partida fica (${JSON.stringify(ls)})`);
  const ch = await ev(`window.__mock.chamadas`);
  ok(ch.length === 7, `7 chamadas ao OpenRouter simulado: ${ch.map(c => c.tipo).join(", ")}`);
  ok(ch.every(c => c.url === "https://openrouter.ai/api/v1/chat/completions" && c.metodo === "POST" && c.auth === "Bearer sk-or-…" && c.modelo === "anthropic/claude-sonnet-5.5" && c.max_tokens === 7000 && c.response_format && c.reasoning),
    "toda chamada: POST no endpoint certo, Bearer com a chave colada, Sonnet 5.5, max_tokens 7000, response_format e reasoning");
  writeFileSync(join(SAIDA, "prompts-partida-A.txt"), (await ev(`window.__mock.prompts`)).map((p, i) => `===== chamada ${i + 1}\n${p}`).join("\n\n"));
  for (let i = 0; i < 30 && !downloads.length; i++) await sleep(200);
  const arquivos = readdirSync(BAIXADOS);
  ok(arquivos.some(f => /^vesper-.*\.json$/.test(f)), `o navegador gravou o download: ${arquivos.join(", ") || "(nada)"}`);

  // A2. A partida terminada, reaberta sem chave lembrada, vai direto aos destinos.
  await carregar();
  await clicar("#continuar");
  await esperar(`document.querySelector(".perg") || document.getElementById("chave")`, 5000);
  ok(await existe(".perg"), "reaberta, a partida terminada mostra os destinos sem pedir a chave");
});

// B. Fechar e reabrir no meio, SEM ter marcado "lembrar a chave".
await cenario("B. continuar a partida salva sem 'lembrar'", async () => {
  await limparTudo();
  await comecarComChave({ lembrar: false });
  await jogarRodada(1, { escolha: 0 });
  await jogarRodada(2, { escolha: 1 });
  await esperar(naRodada(3));
  const antes = await rodadasSalvas();
  await carregar();
  ok(await existe("#continuar"), "ao reabrir, a tela inicial oferece \"Continuar a partida salva\"");
  await clicar("#continuar");
  await esperar(`document.getElementById("chave")`);
  ok((await tela()).includes("para continuar, cole a chave de novo.") && await chaveDeRetomada(),
    "pede a chave de novo, com o botão \"Continuar a partida\" e sem modo ensaio nem troca de modelo");
  await print("B1-continuar-pede-chave");
  await ev(`document.getElementById("chave").value = "sk-or-v1-chave-falsa-de-teste"`);
  await clicar("#seguir");
  await esperar(`document.getElementById("vez") || document.querySelector(".pcard")`, 5000);
  const onde = await ondeEsta();
  await print("B2-depois-de-colar-a-chave");
  ok(onde === "a rodada salva" && (await tela()).includes("rodada 3 de 6"), `depois de colar a chave, vai para: ${onde}`);
  if (onde === "a rodada salva") {
    await jogarRodada(3, { escolha: 2 });
    await esperar(naRodada(4));
    const depois = await rodadasSalvas();
    ok(depois === antes + 1, `a partida salva continua de onde parou (${antes} rodadas antes, ${depois} depois)`);
  }
});

// C. Fechar e reabrir no meio, COM "lembrar a chave".
await cenario("C. continuar a partida salva com 'lembrar'", async () => {
  await limparTudo();
  await comecarComChave({ lembrar: true });
  await jogarRodada(1, { escolha: 2 });
  await esperar(naRodada(2));
  await carregar();
  await clicar("#continuar");
  await esperar(`document.getElementById("vez")`);
  ok((await tela()).includes("rodada 2 de 6"), "com \"lembrar\", Continuar volta à rodada 2 sem pedir a chave");
  await jogarRodada(2, { escolha: 0 });
  await esperar(naRodada(3));
  ok(true, "e a partida segue para a rodada 3");
});

// D. A chave fica sem crédito no meio da noite (HTTP 402).
await cenario("D. HTTP 402 no meio da partida", async () => {
  await limparTudo();
  await comecarComChave();
  await jogarRodada(1, { escolha: 0 });
  await esperar(naRodada(2));
  const antes = await ev(`window.__mock.chamadas.length`);
  await ev(`window.__mock.falhas.push({ status: 402, corpo: { error: { code: 402, message: "Insufficient credits" } } })`);
  await jogarRodada(2, { escolha: 1 });
  await esperar(`document.getElementById("chave")`);
  ok((await tela()).includes("o openrouter recusou a chave") && await chaveDeRetomada(),
    "o 402 (ao escrever a rodada 3) leva à tela da chave, com o aviso e o botão \"Continuar a partida\"");
  ok(await ev(`window.__mock.chamadas.length`) === antes + 1, "o 402 não é repetido");
  info(`partida salva no localStorage nesse momento: ${await rodadasSalvas()} rodadas`);
  await print("D1-402-tela-da-chave");
  await ev(`document.getElementById("chave").value = "sk-or-v1-outra-chave-com-credito"`);
  await clicar("#seguir");
  await esperar(`document.getElementById("vez") || document.querySelector(".pcard")`, 10000);
  const onde = await ondeEsta();
  await print("D2-depois-da-nova-chave");
  ok(onde === "a rodada salva" && (await tela()).includes("rodada 3 de 6"), `depois de colar outra chave, vai para: ${onde}`);
  const ult = (await ev(`window.__mock.chamadas`)).slice(-1)[0];
  ok(ult.tipo === "rodada 3" && ult.fim === "redito" && ult.modelo === "anthropic/claude-sonnet-5.5",
    `a rodada 3 é escrita com a chave nova e o mesmo modelo (${ult.tipo}, …${ult.fim}, ${ult.modelo})`);
  ok(await rodadasSalvas() === 3, "e a partida salva passa a ter 3 rodadas");
});

// E. Três erros 500 seguidos, depois "Tentar de novo".
await cenario("E. erros 500 e 'Tentar de novo'", async () => {
  await limparTudo();
  await ev(`window.__mock.falhas.push({ status: 500, corpo: "erro" }, { status: 500, corpo: "erro" }, { status: 500, corpo: "erro" })`);
  await comecarComChave();
  await esperar(`document.getElementById("tentar")`, 30000);
  ok((await tela()).includes("não deu para escrever esta parte"), `3 erros 500 levam à tela "o narrador tropeçou" (${await ev("window.__mock.chamadas.length")} tentativas)`);
  await clicar("#tentar");
  await esperar(naRodada(1));
  ok(true, "\"Tentar de novo\" escreve a rodada 1");
});

// F. O provedor recusa response_format (400) e depois devolve vazio por limite de tokens.
await cenario("F. 400 response_format e resposta vazia por limite", async () => {
  await limparTudo();
  await ev(`window.__mock.falhas.push({ status: 400, corpo: '{"error":{"message":"Provider does not support response_format"}}' }, { vazio: true })`);
  await comecarComChave();
  await esperar(naRodada(1), 30000);
  const ch = await ev(`window.__mock.chamadas`);
  ok(ch[0].response_format && !ch[1].response_format, "depois do 400 que cita response_format, o parâmetro sai");
  ok(ch[2] && ch[2].max_tokens === 2 * ch[1].max_tokens, `resposta vazia com finish_reason length dobra o max_tokens (${ch.map(c => c.max_tokens).join(" → ")})`);
});

// H. Duas pessoas no mesmo aparelho.
await cenario("H. duas pessoas no mesmo aparelho", async () => {
  await limparTudo();
  await comecarComChave({ nomes: ["Sol", "Dona Nara"] });
  await jogarRodada(1, { nomes: ["Sol", "Dona Nara"], escolha: 1, prints: "H1" });
  await esperar(naRodada(2));
  const p2 = await ev(`window.__mock.prompts[1]`);
  ok(/- Sol: "/.test(p2) && /- Dona Nara: "/.test(p2), "o prompt da rodada 2 leva as decisões das duas pessoas");
});

// I. Modo ensaio pelo endereço #ensaio, de ponta a ponta.
await cenario("I. #ensaio de ponta a ponta", async () => {
  await limparTudo();
  await carregar("#ensaio");
  await esperar(`document.querySelector(".pcard")`);
  await clicar('.pcard[data-n="Sol"]'); await clicar("#comecar");
  for (let n = 1; n <= 6; n++) await jogarRodada(n, { escolha: n % 3 });
  await esperar(`document.querySelector(".perg")`);
  ok(true, "o ensaio chega aos destinos");
  ok((await ev(`window.__mock.chamadas.length`)) === 0, "o ensaio não chama a rede");
  ok(await ev(`localStorage.getItem("vesper.partida") === null`), "o ensaio não salva partida");
});

ok(!erros.length, `exceções de JavaScript na página: ${erros.length ? erros.join(" | ") : "nenhuma"}`);
try { await enviar("Browser.close"); } catch {}
nav.kill();
const txt = relatorio.join("\n");
writeFileSync(join(SAIDA, "relatorio.txt"), txt + "\n");
const falhas = relatorio.filter(l => l.startsWith("FALHA")).length;
const oks = relatorio.filter(l => l.startsWith("OK")).length;
console.log(txt + `\n\n${oks} ok, ${falhas} falha(s). Prints, partida baixada e prompts em: ${SAIDA}`);
process.exit(falhas ? 1 : 0);
