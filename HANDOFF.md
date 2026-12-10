# HANDOFF — para outra IA continuar o Vésper

Escrito para quem vai continuar o projeto sem poder falar com o autor (`yrv`). Leia este arquivo
inteiro antes de mexer em qualquer coisa. O que não está comprovado no repositório ou em
`conversas/` vem marcado como **a confirmar**.

---

## 1. O que é o projeto

**Vésper** é um jogo de histórias por rodadas que roda inteiro numa página HTML, sem servidor:
https://undecillion.github.io/vesper/ (o mesmo `index.html` deste repositório).

- A pessoa escolhe um de oito personagens. Cada personagem tem um desejo, um rival e um trunfo.
- A noite tem seis rodadas. Em cada uma, quem joga escolhe uma de três opções marcadas
  (**[desejo]**, **[rival]**, **[cidade]**) ou escreve o que quer fazer.
- **Um único narrador**, um modelo de linguagem chamado pelo OpenRouter, escreve a rodada de
  todos os personagens de uma vez, a partir de um estado único do mundo. Os personagens sem
  jogador são movidos por ele, conforme o próprio desejo.
- No fim saem o destino de cada personagem, a crônica da noite, três perguntas de um toque e um
  resumo da partida de quem jogou ("a sua noite").

É a versão final do projeto-experimento da disciplina **CIN0055 — Tendências em Mídia e
Interação** (CIn/UFPE, 2026.2), tema 8: narrativa gerativa e coautoria.

**A pergunta sobre o futuro:**

> Quando cada pessoa vive a sua história num mundo comum, o que faz essas histórias virarem uma
> só: o mundo, os papéis ou um narrador que vê todo mundo?

Ela vem de dois efeitos do mapa de futuro do autor (movimento 2), que brigam entre si:
- **e2.1.1:** com ficção sob medida, a conversa sobre a obra perde o referente comum;
- **e2.2.1:** o objeto comum volta como especificação reproduzível (a semente, o cânone, o mundo).

O caminho até aqui teve três versões. Os detalhes estão em `REGISTRO.md` e `RELATORIO.md`:
1. **Outubro (teste em 27/10):** histórias geradas a partir de um cânone escrito pelo autor, lidas
   em duplas. Não está neste repositório (ver a premissa 1).
2. **Forja (19/11):** a turma fundou o mundo Vésper ao vivo e cada pessoa jogou cenas geradas uma
   a uma. O mundo prendeu, mas as histórias saíram desconexas. O código está em
   `historico/forja-19-11/`.
3. **Vésper (10/12):** esta versão. Papéis claros na tela e um narrador que vê todos.

---

## 2. O que é cada parte

| caminho | o que é |
|---|---|
| `index.html` | **O jogo inteiro.** Três blocos `<script>`: `demo` (JSON da partida gravada), `motor` (a lógica, sem DOM) e `ui` (as telas). Mais o CSS. |
| `index.html` → `<script id="motor">` | O mundo (`MUNDO`, `LEIS`, `LUGARES`, `PERSONAGENS`, `EVENTOS`, `RODADAS`), os prompts (`SISTEMA`, `ESTILO`, `promptRodada`, `promptDesfecho`), a validação da resposta (`sanearRodada`, `sanearDesfecho`), a chamada ao OpenRouter (`chamar`) e o modo ensaio (`ensaioRodada`, `ensaioDesfecho`). Termina com `module.exports = Motor` quando existe `module`, para as ferramentas de Node usarem o mesmo código. |
| `index.html` → `<script id="ui">` | As telas: `telaInicio`, `telaSobre`, `telaMundo`, `telaChave`, `telaElenco`, `telaNoite` (o mapa da rodada), `telaCena`, `telaDestinos` (destinos, crônica, perguntas, "a sua noite", download). Guarda a partida no `localStorage` (`vesper.partida`, `vesper.modelo` e, só se a pessoa marcar "lembrar", `vesper.chave`). |
| `index.html` → `<script id="demo">` | A partida gravada em 10/12 com o Claude Sonnet 5.5: Sol jogada (pelo Claude Code, no lugar do autor), os outros sete com o narrador. |
| `ferramentas/gravar_demo.mjs` | Joga uma partida inteira sem navegador, com o mesmo motor e uma política fixa de escolhas. `--ensaio` roda sem modelo. `--embutir` grava a partida como demonstração dentro do `index.html`. |
| `ferramentas/jogar.mjs` | Joga pelo terminal, rodada a rodada, com escolhas feitas à mão, guardando o estado num `.json` (`novo`, `rodada`, `ver`, `escolher`, `desfecho`, `embutir`). A demonstração atual foi gravada assim. |
| `.env.example` | O nome da variável da chave (`OPENROUTER_API_KEY`), usada só pelas ferramentas. |
| `docs/tela-rodada.png` | Print de uma rodada da partida gravada. |
| `README.md` | Para quem visita: o que é, a pergunta, a tecnologia, como usar, o que se espera. |
| `REGISTRO.md` | O que a turma fez, o que mudou por causa disso e o que não mudou (formato da disciplina). |
| `RELATORIO.md` | O relatório curto do experimento: as três versões, os números de 19/11, a resposta parcial. |
| `RELATORIO-COMPLETO.md` | O relatório longo, escrito pela IA que acompanhou o projeto. |
| `PROCESSO.md` | Como o projeto foi feito, etapa por etapa, com o que foi pedido à IA, aceito e recusado. |
| `historico/vesper-19-11.md` | O mundo Vésper completo, as 29 cenas de 19/11, a análise dos 12 mecanismos do que deu errado. |
| `historico/notas-19-11.md` | Os números da sessão de 19/11. |
| `historico/forja-19-11/` | O código da versão de 19/11 (Python, só biblioteca padrão): servidor, cenas por jogador, painel do professor. É histórico; não é a versão atual. |
| `conversas/` | As conversas com o Claude Code que fizeram o projeto, limpas. Comece pelo `LEIA-ME.md` de lá. |
| `apresentacao/` | Os slides de 19/11 e de 10/12, em PDF e HTML. |
| `divulgacao/` | O texto para o grande público, a capa e as imagens com legendas. |

---

## 3. Premissas e decisões que não se deve desfazer

1. **Nada do universo de ficção do autor entra aqui.** O experimento de outubro usou um universo
   autoral inédito, e é propriedade intelectual do autor, não publicada. Nem nomes, nem trechos,
   nem o resumo usado em outubro. É por isso que outubro só aparece descrito de forma genérica.
2. **O mundo é Vésper como a turma fundou em 19/11.** As 10 leis, os 4 lugares, os 8 personagens
   e os 4 eventos ficam. A única mudança foi a lei 3 (mentir é crime para todos, menos para o
   Oráculo), que repõe um voto perdido. Enxugar o mundo apagaria contribuições da turma, e o mundo
   foi o que mais prendeu nas duas sessões (`REGISTRO.md`, parte 3).
3. **Uma chamada ao modelo escreve a rodada de todos, com o estado inteiro.** É a hipótese em teste.
   Em 19/11 cada cena era gerada isolada, e o mesmo personagem apareceu em três lugares ao mesmo
   tempo. Voltar a uma chamada por jogador desfaz o experimento.
4. **O arco é preso às rodadas:** rodada 1, os grilos calam; 3, o Oráculo diz a verdade; 5, os
   lampiões falham; 6, o Lete sobe. Em 19/11 o jogo fechou antes da virada.
5. **Página estática, sem servidor, com a chave de quem joga.** A chave fica no navegador e vai
   direto ao OpenRouter. Nunca hospedar com a chave do autor (cada visitante gastaria o crédito dele)
   e nunca pôr uma chave no repositório.
6. **Primeiro o jogo solo e público.** O jogo é para qualquer pessoa jogar sozinha, de qualquer
   lugar. Jogar com mais gente num aparelho só existe, mas é secundário. Não há multijogador em
   vários aparelhos: exigiria servidor e alguém pagando a chave de todos.
7. **A demonstração é uma partida real.** Quem não tem chave vê uma partida gravada com o modelo de
   verdade, não um texto de ensaio.
8. **Os colegas que jogaram em 19/11 são J1, J2 e J3.** Não reintroduzir apelidos nem nomes.
9. **O motor não toca no DOM.** As ferramentas de Node carregam o bloco `motor` com
   `new Function("module", código)`. Qualquer referência a `document` ou `window` ali quebra as
   ferramentas.
10. **Português do Brasil** nos textos do jogo e nos documentos.

---

## 4. Como rodar do zero

**Não há nada para instalar para jogar.**

1. **Ver o jogo:** abra https://undecillion.github.io/vesper/ ou dê dois cliques no `index.html`
   (funciona direto do disco, `file://`).
2. **Ver a partida gravada, sem chave:** toque em *Ver uma partida gravada*. Atalhos de endereço:
   `index.html#demo` (rodada 1), `#demo:4` (rodada 4), `#demo:4:Sol` (a cena da Sol na rodada 4),
   `#demo:fim` (destinos, crônica e "a sua noite").
3. **Testar o fluxo inteiro sem modelo:** `index.html#ensaio`. O texto é falso e não gasta nada.
4. **Jogar de verdade:** toque em *Jogar* e cole uma chave do OpenRouter (https://openrouter.ai/keys,
   com crédito). Uma partida faz 7 chamadas; a gravada custou US$ 0,16 com o Sonnet 5.5.

**Ferramentas de terminal** (opcionais): Node 20 ou mais novo; foram usadas com o Node 20.20.2.
Não há dependências nem `npm install`.

```sh
node ferramentas/gravar_demo.mjs --ensaio          # partida inteira sem modelo; não altera o index.html

cp .env.example .env                               # e cole a chave em OPENROUTER_API_KEY
node ferramentas/jogar.mjs novo     --estado minha.json --humanos "Sol"
node --env-file=.env ferramentas/jogar.mjs rodada   --estado minha.json
node ferramentas/jogar.mjs ver      --estado minha.json
node ferramentas/jogar.mjs escolher --estado minha.json --nome Sol --opcao 2   # ou --livre "texto"
#   ... repita rodada / ver / escolher até a rodada 6 ...
node --env-file=.env ferramentas/jogar.mjs desfecho --estado minha.json
node ferramentas/jogar.mjs embutir  --estado minha.json   # só se quiser trocar a demonstração
```

Sem chave, troque a chave por `--ensaio` nos comandos `rodada` e `desfecho`. Para conferir a
sintaxe da página depois de editar, rode `node ferramentas/gravar_demo.mjs --ensaio`, que carrega o
motor de dentro do `index.html`, e abra `index.html#ensaio` no navegador.

**Publicar:** o GitHub Pages serve a branch `main`, pasta raiz. Um push na `main` atualiza o site
em cerca de um minuto.

**A versão de 19/11** (`historico/forja-19-11/`) tem o próprio README: Python 3.10+, só biblioteca
padrão, `python servidor.py --ensaio` sem modelo. Ela precisava de um túnel público para a turma
entrar pelo celular. Não é a versão atual.

---

## 5. Estado atual

**Funciona (verificado em 10/12):**
- a página abre no navegador do disco e pelo GitHub Pages;
- a demonstração inteira, do mapa da rodada 1 até "a sua noite";
- o modo ensaio, de ponta a ponta;
- uma partida real com o Sonnet 5.5 pelo `jogar.mjs`, com o mesmo motor da página: 6 rodadas mais
  o desfecho, 7 chamadas, US$ 0,1552, cerca de 8 s por rodada;
- o OpenRouter aceita chamadas de uma página (CORS liberado; conferido com uma requisição
  `OPTIONS`).

**Pela metade:**
- **Ninguém jogou esta versão.** Nem a turma, nem uma pessoa de fora. A única partida com o modelo
  foi jogada pelo Claude Code, no lugar do autor.
- **Uma partida real no navegador, com chave, nunca foi feita de ponta a ponta.** O motor é o
  mesmo da partida gravada e o CORS foi conferido, mas o caminho da tela com uma chave colada está
  **a confirmar**.
- As respostas das três perguntas do fim ficam no navegador de quem joga. Só saem se a pessoa
  baixar a partida (`.json`) e mandar o arquivo.
- O tempo até cada escolha ("a sua noite") só é medido no navegador. O `jogar.mjs` não grava esse
  tempo, por isso a partida gravada não mostra a mediana.

**Imperfeições conhecidas na partida gravada:**
- uma cena com 64 palavras, acima do limite de 60;
- uma opção marcada como [desejo] que pouco tinha a ver com o desejo da Sol;
- dois destinos que se contradizem: o de Iraê diz "longe de Tavo", e o de Tavo o põe ao lado dela.

**Quebrado:** nada conhecido.

---

## 6. Próximos passos, em ordem

1. **Uma partida no navegador com uma chave de verdade**, para fechar o item "a confirmar" acima.
2. **Pessoas jogando**, sozinhas ou em grupo, mandando o `.json` baixado no fim. Comparar as três
   perguntas com as de 19/11 (`historico/notas-19-11.md`).
3. **Conferir o que o prompt já pede e o modelo às vezes não cumpre:** limite de palavras por cena e
   coerência entre os destinos. A validação está em `sanearRodada` e `sanearDesfecho`.
4. **Separar as causas** com um sorteio entre três condições: narrador único com cartão de papel;
   narrador único sem cartão; um narrador por jogador, como no Forja.
5. **Voltar às duplas de outubro:** depois de jogar, cada pessoa conta à outra a história da outra.
6. **Um mundo que dura semanas**, com sessões que herdam os fatos das anteriores.

Os itens 4 a 6 vêm do `RELATORIO.md`, seção 9.

---

## 7. Armadilhas conhecidas

- **Modelos que pensam gastam o limite de tokens antes de responder.** Em 18/11 a fundação do mundo
  voltou vazia por isso. O motor usa `reasoning: {effort: "low"}` e, se a resposta vier vazia com
  `finish_reason: "length"`, dobra o `max_tokens` e tenta de novo.
- **Erros de chave não são repetidos.** HTTP 401, 402 e 403 viram `FalhaChave` e voltam para a tela
  da chave. Em 10/12, um 401 "User not found" veio de uma chave lida no meio do salvamento do arquivo.
- **Se um modelo não aceitar `response_format` ou `reasoning`,** o motor tira o parâmetro e tenta de
  novo, depois de um HTTP 400 que o cite.
- **A demonstração mora dentro do `index.html`.** O `embutir` troca o conteúdo de
  `<script id="demo" type="application/json">` e escapa `</` no JSON. Não edite esse bloco à mão.
- **Prints de celular com o Edge sem janela:** o Edge headless não fica mais estreito que uns
  500 px. Os prints de celular deste projeto foram feitos com 520 px.
- **Windows:** o git avisa sobre LF e CRLF ao fazer commit; é inofensivo.
- **O `historico/forja-19-11/` é Python e tem outra arquitetura** (servidor, eco, cruzamento
  sorteado). Não misture com o motor atual.

---

## 8. Contas e chaves

- **OpenRouter:** quem joga usa a própria chave, criada em https://openrouter.ai/keys, numa conta
  com crédito. Modelos usados: `anthropic/claude-sonnet-5.5` (padrão) e `anthropic/claude-haiku-5.5`.
  Nas ferramentas, a chave vai na variável `OPENROUTER_API_KEY` (ver `.env.example`) ou num arquivo
  passado com `--chave-arquivo`.
- **GitHub:** o repositório e o GitHub Pages estão na conta `undecillion`. Para publicar mudanças é
  preciso acesso de escrita a esse repositório.
- Nenhum outro serviço. Não há banco de dados nem servidor.

---

## Teste do handoff

*(Esta seção é preenchida depois do teste: uma IA sem contexto recebe só o repositório e o pedido
"Leia o HANDOFF.md, rode o projeto e proponha o próximo passo".)*
