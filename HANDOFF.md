# HANDOFF — para outra IA continuar o Vésper

Escrito para quem vai continuar o projeto sem poder falar com quem o fez (`yrv`). Leia este arquivo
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

Ela vem de dois efeitos do mapa de futuro de `yrv` (movimento 2), que brigam entre si:
- **e2.1.1:** com ficção sob medida, a conversa sobre a obra perde o referente comum;
- **e2.2.1:** o objeto comum volta como especificação reproduzível (a semente, o cânone, o mundo).

O caminho até aqui teve três versões. Os detalhes estão em `REGISTRO.md` e `RELATORIO.md`:
1. **Outubro (teste em 27/10):** histórias geradas a partir de um cânone escrito por `yrv`, lidas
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
| `index.html` → `<script id="demo">` | A partida gravada em 10/12 com o Claude Sonnet 5.5: Sol jogada (pelo Claude Code, no lugar de `yrv`), os outros sete com o narrador. |
| `ferramentas/gravar_demo.mjs` | Joga uma partida inteira sem navegador, com o mesmo motor e uma política fixa de escolhas. `--ensaio` roda sem modelo. `--embutir` grava a partida como demonstração dentro do `index.html`. |
| `ferramentas/jogar.mjs` | Joga pelo terminal, rodada a rodada, com escolhas feitas à mão, guardando o estado num `.json` (`novo`, `rodada`, `ver`, `escolher`, `desfecho`, `embutir`). A demonstração atual foi gravada assim. |
| `ferramentas/testar_pagina.mjs` | Joga a página de verdade num navegador sem janela, pelo protocolo de depuração (CDP), com um OpenRouter falso (`ferramentas/openrouter_falso.js`) que devolve a partida gravada. Sem rede e sem chave. São 30 verificações: partida inteira, `.json` baixado, retomada com e sem "lembrar", erros 402, 500, 400 e `length`, duas pessoas, modo ensaio. |
| `.env.example` | O nome da variável da chave (`OPENROUTER_API_KEY`), usada só pelas ferramentas. |
| `AGENTS.md` | Aponta para este arquivo e repete quatro regras. |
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

1. **Nada do universo de ficção de `yrv` entra aqui.** O experimento de outubro usou esse
   universo, que é inédito e propriedade intelectual de `yrv`. Nem nomes, nem trechos, nem o resumo
   usado em outubro. É por isso que outubro só aparece descrito de forma genérica.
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
   direto ao OpenRouter. Nunca hospedar com a chave de `yrv` (cada visitante gastaria o crédito de
   `yrv`) e nunca pôr uma chave no repositório.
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
node --experimental-websocket ferramentas/testar_pagina.mjs   # joga a página num Edge sem janela, sem rede

cp .env.example .env                               # e cole a chave em OPENROUTER_API_KEY
node ferramentas/jogar.mjs novo     --estado vesper-minha.json --humanos "Sol"
node --env-file=.env ferramentas/jogar.mjs rodada   --estado vesper-minha.json
node ferramentas/jogar.mjs ver      --estado vesper-minha.json
node ferramentas/jogar.mjs escolher --estado vesper-minha.json --nome Sol --opcao 2   # ou --livre "texto"
#   ... repita rodada / ver / escolher até a rodada 6 ...
node --env-file=.env ferramentas/jogar.mjs desfecho --estado vesper-minha.json
node ferramentas/jogar.mjs embutir  --estado vesper-minha.json   # só se quiser trocar a demonstração
```

**Sem chave,** tire o `--env-file=.env` e ponha `--ensaio` no fim de `rodada` e de `desfecho`:

```sh
node ferramentas/jogar.mjs rodada   --estado vesper-minha.json --ensaio
node ferramentas/jogar.mjs desfecho --estado vesper-minha.json --ensaio
```

Os arquivos `vesper-*.json` ficam fora do git (`.gitignore`). **Depois de editar a página,** rode o
`gravar_demo.mjs --ensaio`, que carrega o motor de dentro do `index.html`, e o `testar_pagina.mjs`,
que joga a página inteira e sai com código 1 se algo falhar.

**Publicar:** o GitHub Pages serve a branch `main`, pasta raiz. Um push na `main` atualiza o site
em cerca de um minuto.

**A versão de 19/11** (`historico/forja-19-11/`) tem o próprio README: Python 3.10+, só biblioteca
padrão, `python servidor.py --ensaio` sem modelo. Ela precisava de um túnel público para a turma
entrar pelo celular. Não é a versão atual.

---

## 5. Estado atual

**A entrega.** A versão final foi entregue em 10/12, para o prazo de 13/12 da disciplina, e o
repositório ficou público no mesmo dia. O que vier depois é continuação, não entrega.

**Funciona (verificado em 10/12):**
- a página abre do disco e pelo GitHub Pages;
- a demonstração inteira, do mapa da rodada 1 até "a sua noite";
- o modo ensaio, de ponta a ponta;
- **a página joga uma partida inteira com uma chave colada**, contra um OpenRouter falso. Passam as
  30 verificações do `ferramentas/testar_pagina.mjs`, que cobrem:
  - as 7 chamadas;
  - o `.json` baixado com as respostas e os tempos;
  - a retomada, com e sem "lembrar";
  - os erros 402, 500, 400 e `length`;
  - duas pessoas no mesmo aparelho;
- uma partida real com o Sonnet 5.5 pelo `jogar.mjs`, com o mesmo motor da página: 6 rodadas mais
  o desfecho, 7 chamadas, US$ 0,1552, cerca de 8 s por rodada;
- o OpenRouter aceita chamadas de uma página (CORS liberado; conferido com requisições `OPTIONS`,
  inclusive com `Origin: null`, que é a origem de uma página aberta do disco);
- uma partida no navegador com uma chave de verdade: `yrv` jogou uma no GitHub Pages, com a própria
  chave, durante a apresentação de 10/12, e ela funcionou (relato de `yrv`). O painel do OpenRouter
  lista as chamadas sob o app "Vesper", de undecillion.github.io; "Vesper" é o nome que a página
  manda no cabeçalho `X-Title`.

**Pela metade:**
- **Quase ninguém jogou esta versão.** Nem a turma, nem uma pessoa de fora. Houve duas partidas com
  o modelo: a gravada, jogada pelo Claude Code no lugar de `yrv`, e uma de `yrv`, no GitHub Pages,
  durante a apresentação de 10/12. Só a gravada tem o texto no repositório.
- **A retomada com uma chave de verdade não foi feita.** A partida de `yrv` foi na versão da manhã
  (`223fb95`), antes da correção da retomada (`d86ff11`). Fechar a aba no meio e continuar, colando
  a chave, só foi conferido com o OpenRouter falso. Continua **a confirmar**.
- As respostas das três perguntas do fim ficam no navegador de quem joga. Só saem se a pessoa
  baixar a partida (`.json`) e mandar o arquivo.
- O tempo até cada escolha ("a sua noite") só é medido no navegador. O `jogar.mjs` não grava esse
  tempo, por isso a partida gravada não mostra a mediana.

**Imperfeições conhecidas na partida gravada:**
- uma cena com 64 palavras, acima do limite de 60;
- uma opção marcada como [desejo] que pouco tinha a ver com o desejo da Sol;
- dois destinos que se contradizem: o de Iraê diz "longe de Tavo", e o de Tavo o põe ao lado dela.

**Quebrado:** nada conhecido. O defeito da retomada, achado no teste do handoff, foi corrigido em
`d86ff11` (ver a última seção).

---

## 6. Próximos passos, em ordem

1. **A retomada com uma chave de verdade**, pelo GitHub Pages: jogar duas rodadas, fechar a aba,
   abrir de novo e continuar, colando a chave. A partida com chave já funcionou no navegador
   (seção 5); falta a retomada. Fecha o item "a confirmar" acima.
2. **Pessoas jogando**, sozinhas ou em grupo, mandando o `.json` baixado no fim. Em 19/11 eram
   quatro perguntas (`historico/notas-19-11.md`), e só uma se compara direto: "você sabe contar o
   que aconteceu com outro personagem?" (em 19/11, 1 de 3). As outras mudaram:
   - "De quem é esta história?" ganhou outras opções ("da turma" não existe mais);
   - "o que mais prendeu" virou "o que mais fez as histórias parecerem uma só?";
   - "reconheceu algo seu?" saiu, porque o mundo não é mais fundado na hora.
3. **Conferir o que o prompt já pede e o modelo às vezes não cumpre:** limite de palavras por cena e
   coerência entre os destinos. A validação está em `sanearRodada` e `sanearDesfecho`.
4. **Separar as causas** com um sorteio entre três condições: narrador único com cartão de papel;
   narrador único sem cartão; um narrador por jogador, como no Forja.
5. **Voltar às duplas de outubro:** depois de jogar, cada pessoa conta à outra a história da outra.
6. **Um mundo que dura semanas**, com sessões que herdam os fatos das anteriores.
7. **Um juiz cego da prosa**, para saber se uma reação veio do encontro ou de uma cena mais bem
   escrita.

Os itens 2 e 4 a 7 vêm do `RELATORIO.md`, seção 9 (lá são os itens 1 a 5).

---

## 7. Armadilhas conhecidas

- **Modelos que pensam gastam o limite de tokens antes de responder.** Em 18/11 a fundação do mundo
  voltou vazia por isso. O motor usa `reasoning: {effort: "low"}` e, se a resposta vier vazia com
  `finish_reason: "length"`, dobra o `max_tokens` e tenta de novo.
- **Erros de chave não são repetidos.** HTTP 401, 402 e 403 viram `FalhaChave` e levam à tela da
  chave. Com uma partida em andamento, a `telaChave` recebe o que retomar (`telaChave(erro,
  retomar)`), e a chave nova continua a partida de onde parou. Até `d86ff11`, essa tela abria o
  elenco, e a partida nova apagava a salva. Em 10/12, um 401 "User not found" veio de uma chave lida
  no meio do salvamento do arquivo.
- **Sem "lembrar", a chave não fica guardada.** A partida fica no `localStorage`, e *Continuar a
  partida salva* pede a chave de novo. No celular, trocar de aplicativo pode recarregar a aba.
- ***Jogar*, com uma partida salva, começa outra.** A primeira rodada nova apaga a salva. Só
  *Continuar a partida salva* volta a ela.
- **Se um modelo não aceitar `response_format` ou `reasoning`,** o motor tira o parâmetro e tenta de
  novo, depois de um HTTP 400 que o cite.
- **A demonstração mora dentro do `index.html`.** O `embutir` troca o conteúdo de
  `<script id="demo" type="application/json">` e escapa `</` no JSON. Não edite esse bloco à mão.
- **Prints de celular com o Edge sem janela:** o Edge headless não fica mais estreito que uns
  500 px. Os prints de celular deste projeto foram feitos com 520 px.
- **O `testar_pagina.mjs` usa a porta 9333** e, por padrão, o Edge do Windows. Em outro sistema,
  ponha o caminho do Chrome ou do Chromium na variável `NAVEGADOR`. No Node 20, ele precisa da opção
  `--experimental-websocket`.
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

**Quem testou.**
- Uma conversa nova do Claude Code (modelo Claude Opus 5.5), aberta como subagente em 10/12, às
  13h35. Ela não tinha nada da conversa que fez o projeto: só uma cópia do repositório no commit
  `ddf30d7` e o pedido abaixo.
- Levou cerca de 15 minutos e 46 chamadas de ferramenta.
- A transcrição está em
  [`conversas/subagentes/agent-a6c6a3effa195533a.md`](conversas/subagentes/agent-a6c6a3effa195533a.md).

**O pedido:** *"Leia o HANDOFF.md, rode o projeto e proponha o próximo passo."*
- **As condições:** trabalhar só dentro da cópia; sem chave do OpenRouter, sem procurar chaves e sem
  chamadas pagas; sem commit nem push.
- **O ambiente informado:** Windows com Node 20 e o caminho do Edge.
- **A resposta pedida:** até 400 palavras, com o que rodou, onde o HANDOFF falhou e o próximo passo.

**O que ela fez.**
- Rodou o `gravar_demo.mjs --ensaio` e o ciclo do `jogar.mjs` com `--ensaio`. Conferiu que o
  `index.html` não muda e que o `embutir`, numa cópia, reproduz o arquivo byte a byte.
- Conferiu a partida gravada contra a seção 5: o custo, as 7 chamadas e as imperfeições.
- Tirou prints sem janela de `#demo`, `#demo:4:Sol`, `#demo:fim` e `#ensaio`.
- Para o item "a confirmar" (a partida no navegador com chave), escreveu um teste que dirige a
  página pelo protocolo de depuração do Edge, com o `fetch` trocado por um OpenRouter falso.
  Passaram 24 de 26 verificações.
- Conferiu que o GitHub Pages serve o `index.html` do HEAD e que o OpenRouter aceita o preflight
  CORS com `Origin: null`.

**O que ela achou quebrado.**
- **O defeito:** as duas falhas eram o mesmo defeito, e era real. Sem "lembrar a chave", que é o
  padrão, *Continuar a partida salva* pedia a chave e abria a escolha de personagens, e a partida
  nova apagava a salva. O mesmo acontecia depois de um 402 (sem crédito) no meio da noite.
- **A causa:** a `telaChave` sempre levava à `telaElenco`.
- **Por que importa:** no celular, trocar de aplicativo pode recarregar a aba. Assim se perdiam a
  partida e as respostas do fim, que são o único dado do experimento.

**Onde o HANDOFF falhou** (na versão do commit `ddf30d7`):
1. A seção 2 listava `RELATORIO-COMPLETO.md`, `PROCESSO.md` e `divulgacao/`, que ainda não
   existiam naquele commit. O prazo da entrega e o estado do repositório só apareciam nas conversas
   e no `git log`.
2. A seção 4 dizia "troque a chave por `--ensaio`", mas o comando não tinha chave: tinha
   `--env-file=.env`. A troca ao pé da letra falha (".env: not found", "bad option: --ensaio"). O
   arquivo de exemplo, `minha.json`, também não estava no `.gitignore`.
3. A seção 7 dizia que os erros de chave "voltam para a tela da chave", sem avisar que dali só saía
   uma partida nova.
4. A seção 6 mandava "comparar as três perguntas com as de 19/11", mas em 19/11 foram quatro, e
   diferentes. Só uma se compara direto.
5. A seção 6 dizia que os itens 4 a 6 vinham do `RELATORIO.md`, seção 9. A seção tem cinco itens, e
   o quinto, o juiz cego da prosa, tinha ficado de fora daqui.

**Fora das condições,** pelo relato da própria IA:
- um arquivo gravado por engano na pasta temporária do sistema, depois apagado;
- um GET no GitHub Pages;
- uma requisição `OPTIONS` ao OpenRouter, sem chave.

Nenhum commit e nenhuma chamada paga.

**O próximo passo que ela propôs:** corrigir a retomada e, depois, jogar uma partida com uma chave de
verdade pelo GitHub Pages, fechando a aba no meio.

**O que foi corrigido:**
- **O defeito,** em `d86ff11`. A tela da chave recebe o que retomar e continua a partida de onde
  parou, com o mesmo modelo. Uma partida terminada mostra os destinos sem pedir a chave.
- **O teste dela virou `ferramentas/testar_pagina.mjs`.** As verificações da retomada foram reescritas
  para o comportamento certo, e entraram outras novas. Depois da correção, passam as 30.
- **Os cinco pontos, neste arquivo:**
  - os comandos sem chave, escritos por inteiro;
  - o arquivo `vesper-minha.json`, que o `.gitignore` já cobre;
  - o estado da entrega, na seção 5;
  - a tela da chave, na seção 7;
  - as perguntas comparáveis e o juiz cego, na seção 6.

  Os três documentos que faltavam entraram em commits posteriores (`7ff9df2`, `1656f39` e
  `fba974a`).
- **O próximo passo dela** é agora o passo 1 da seção 6. A correção já foi feita, e uma partida com
  chave já funcionou no navegador; falta a retomada com uma chave de verdade.
