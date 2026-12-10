// Injetado na página antes dos scripts dela, pelo testar_pagina.mjs (Page.addScriptToEvaluateOnNewDocument).
// Troca window.fetch por um OpenRouter falso: nada sai para a rede e nenhuma chave é usada.
// As rodadas devolvidas vêm da própria partida gravada (bloco demo), no formato que o modelo devolve.
// Para simular erros, empurre em window.__mock.falhas: { status, corpo } ou { vazio: true }.
(() => {
  const M = (window.__mock = { chamadas: [], prompts: [], falhas: [], atraso: 250, baixado: null });
  const demo = () => JSON.parse(document.getElementById("demo").textContent);
  const resposta = (status, corpo) =>
    new Response(typeof corpo === "string" ? corpo : JSON.stringify(corpo), { status, headers: { "Content-Type": "application/json" } });

  window.fetch = async (url, opts) => {
    const corpo = JSON.parse(opts.body);
    const prompt = corpo.messages[corpo.messages.length - 1].content;
    const m = prompt.match(/RODADA (\d) DE 6/);
    const auth = String((opts.headers || {}).Authorization || "");
    M.chamadas.push({
      url: String(url), metodo: opts.method, modelo: corpo.model, max_tokens: corpo.max_tokens,
      response_format: !!corpo.response_format, reasoning: !!corpo.reasoning,
      auth: auth.startsWith("Bearer sk-or-") ? "Bearer sk-or-…" : auth.slice(0, 10),
      fim: auth.slice(-6), // o fim da chave (falsa) usada, para saber se a chave nova entrou
      tipo: m ? "rodada " + m[1] : "desfecho",
    });
    M.prompts.push(prompt);
    await new Promise(ok => setTimeout(ok, M.atraso));

    const f = M.falhas.shift();
    if (f && f.vazio) {
      return resposta(200, { id: "simulado", model: corpo.model, choices: [{ message: { role: "assistant", content: "" }, finish_reason: "length" }], usage: {} });
    }
    if (f) return resposta(f.status, f.corpo);

    const D = demo();
    let conteudo;
    if (m) {
      const n = +m[1], R = D.historia[n - 1];
      const humanos = ((prompt.match(/"cenas" tem exatamente estas chaves: ([^.]+)\./) || [])[1] || "")
        .split(",").map(s => s.trim()).filter(Boolean);
      const cenas = {};
      humanos.forEach(h => {
        cenas[h] = R.cenas[h]
          ? { texto: R.cenas[h].texto, opcoes: R.cenas[h].opcoes, resumo: R.cenas[h].resumo }
          : { texto: `${h} ouviu o eco da rodada ${n} e precisou decidir já. (cena simulada para o teste)`,
              opcoes: [{ texto: "Seguir o próprio desejo agora", tipo: "desejo" }, { texto: "Encarar o rival de frente", tipo: "rival" }, { texto: "Correr para outro lugar", tipo: "cidade" }],
              resumo: `${h} decidiu na rodada ${n}.` };
      });
      conteudo = JSON.stringify({ manchete: R.manchete, lugares: R.lugares, cenas, cidade: R.cidade, fatos: R.fatos });
      if (n === 2) conteudo = "```json\n" + conteudo + "\n```"; // os modelos às vezes cercam o JSON
    } else {
      conteudo = JSON.stringify({ destinos: D.destinos, cronica: D.cronica });
    }
    return resposta(200, {
      id: "simulado", model: corpo.model,
      choices: [{ message: { role: "assistant", content: conteudo }, finish_reason: "stop" }],
      usage: { prompt_tokens: 5000, completion_tokens: 1000, cost: 0.02 },
    });
  };

  // Guarda o conteúdo do arquivo que o botão "Baixar a partida" gera.
  const criar = URL.createObjectURL.bind(URL);
  const blobs = {};
  URL.createObjectURL = b => { const u = criar(b); blobs[u] = b; return u; };
  const clique = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function () {
    const b = blobs[this.href];
    if (b) b.text().then(t => { M.baixado = { nome: this.download, texto: t }; });
    return clique.call(this);
  };
})();
