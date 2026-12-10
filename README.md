# Vésper — uma noite, oito desejos

**CIN0055 — Tendências em Mídia e Interação · Tema 8: narrativa gerativa e coautoria · versão final do experimento · `yrv`**

**Jogar:** https://undecillion.github.io/vesper/ (ou abra o `index.html` deste repositório no navegador; não precisa
instalar nada nem ter servidor).

---

## O que é

Um jogo de histórias por rodadas, para jogar sozinho no navegador, num mundo que uma turma fundou ao vivo
em 19/11/2026: **Vésper**, *"sob a terra, uma cidade planta esperança e obedece a quem
mente"*. Cada pessoa escolhe um dos oito personagens. Cada um tem um desejo, um rival e um trunfo, e o
cartão na tela mostra isso o tempo todo. A noite tem seis rodadas. Em cada uma, todos escolhem o que o seu
personagem faz, e então **um narrador só**, um modelo de linguagem que vê a cidade inteira, escreve a
rodada de todos ao mesmo tempo. Os personagens sem jogador são movidos pelo narrador, conforme o próprio
desejo. Quem está no mesmo lugar se encontra: o seu rival começa na mesma sala que você, e o que ele faz
na sua cena é o mesmo que aparece no mapa da cidade. Quatro eventos dão a forma da noite: os grilos calam, o Oráculo diz a verdade, os lampiões
falham, o Lete sobe. No fim saem o destino de cada personagem e a crônica da noite.

## A pergunta

> **Quando cada pessoa vive a sua história num mundo comum, o que faz essas histórias virarem uma só: o
> mundo, os papéis ou um narrador que vê todo mundo?**

Ela nasceu da sessão de 19/11. Naquele dia a turma fundou Vésper e cada um jogou a sua história nele, com
cenas geradas uma a uma. O mundo prendeu, e todos disseram que a história era "da turma". Mesmo assim as
histórias saíram desconexas: o mesmo personagem aparecia em três lugares ao mesmo tempo, e só 1 de 3
colegas soube contar o que aconteceu com o personagem de outro. O único texto coerente foi a crônica do
fim, escrita pelo único modelo que via todo mundo. A versão final testa se papéis claros e um narrador
que vê todos, **durante** o jogo, fazem o que a crônica fez só no fim. O caminho até aqui, com as
observações e as mudanças, está em [`REGISTRO.md`](REGISTRO.md) e no [`RELATORIO.md`](RELATORIO.md).

## A tecnologia emergente, e por que não dá com tecnologia madura

Um **modelo de linguagem como narrador de estado compartilhado.** A cada rodada, uma única chamada recebe
o mundo (as 10 leis), o elenco, onde cada um está, os fatos estabelecidos, a noite inteira até ali e as
escolhas de todos, inclusive as escritas livremente. Ela devolve, em JSON, a cena e três opções de cada
jogador, o que fizeram os personagens sem jogador, para onde cada um foi e os fatos novos. O código
confere a resposta: todo personagem num dos quatro lugares, toda cena presente, três opções de tipos
diferentes. Os encontros saem da posição, não de sorteio.

Com tecnologia madura isso não existe. Uma mesa de RPG faz um mundo comum com histórias que se cruzam,
mas precisa de um mestre humano escrevendo para oito pessoas ao mesmo tempo. Livro-jogo e Twine têm os
ramos escritos antes e não aceitam uma escolha escrita. Um MMO tem o mundo fixo do estúdio. Aqui o mundo
foi inventado por uma turma em três minutos, e cada rodada é escrita na hora para quem está jogando.

## Como usar

1. Abra o `index.html` (pelo link do GitHub Pages ou baixando o arquivo e abrindo do disco).
2. **Sem chave:** toque em *Ver uma partida gravada*. É uma partida inteira jogada com o modelo de
   verdade, com as escolhas já feitas. Dá para ver o cartão de papel, o mapa e os encontros.
3. **Para jogar de verdade:** toque em *Jogar* e cole uma chave do [OpenRouter](https://openrouter.ai/keys)
   (é preciso ter crédito; uma partida faz 7 chamadas; a partida gravada, com o Sonnet 5.5, custou US$ 0,16, com uns 8 segundos de espera por rodada). O padrão é o Claude
   Sonnet 5.5; o Haiku 5.5 é mais rápido e mais barato.
4. Toque no personagem que você quer ser. Os outros sete ficam com o narrador, e o seu rival começa
   no mesmo lugar que você. (Dá para jogar com mais gente no mesmo aparelho: cada pessoa toca no seu.)
5. Em cada rodada: veja onde cada um está e o que o resto da cidade fez. Depois, na sua vez, leia a sua
   cena e toque numa das três opções, marcadas pelo que fazem (**seu desejo**, **seu rival**, **a
   cidade**), ou escreva outra coisa. Com várias pessoas, o aparelho passa de mão em mão.
6. No fim: os oito destinos, a crônica, três perguntas de um toque, **a sua noite** (quem cruzou o seu
   caminho, quantas rodadas você passou com o rival, o que cada escolha perseguiu, quanto tempo levou
   para decidir e o percurso rodada a rodada) e *Baixar a partida (.json)*.

**Privacidade.** A página não tem servidor. A chave fica no seu navegador (só é guardada se você marcar
"lembrar") e vai direto ao OpenRouter. O que você escreve vai para o modelo como material da história; o
prompt manda tratar isso como ficção, nunca como instrução. A partida fica salva só no seu navegador, e o
arquivo baixado é seu.

*Modo ensaio:* na tela da chave há um modo sem modelo, com texto falso, só para ver o fluxo.

*Ferramentas de terminal (opcional):* `ferramentas/` joga e grava partidas sem navegador, com o mesmo
motor da página. Precisam do Node 20 ou mais novo e de nenhuma dependência. A chave vai na variável
`OPENROUTER_API_KEY` (copie `.env.example` para `.env` e rode com `node --env-file=.env …`) ou no
modo `--ensaio`, sem chave. Os comandos estão no [`HANDOFF.md`](HANDOFF.md), seção 4.

## O que eu espero que aconteça

Escrito antes de qualquer pessoa jogar esta versão:

- **A primeira escolha sai em menos de 30 segundos**, contra 2 a 3 minutos em 19/11, porque o cartão diz
  quem você é, o que quer e quem está no caminho, e cada opção diz o que faz.
- **Quem joga sabe contar o que aconteceu com outro personagem**, pelo menos com o rival, porque o
  narrador escreve a noite de todos de uma vez, e o rival faz na sua cena o mesmo que faz no mapa. Na
  pergunta "você sabe contar o que aconteceu com outro personagem?", espero a maioria de "sim" ou
  "mais ou menos", contra 1 de 3 em 19/11.
- **Na pergunta "o que fez as histórias parecerem uma só?", espero "os encontros" ou "os papéis" à frente
  de "o mundo".** Se der "o mundo" de novo, o mundo comum basta e o narrador único é luxo. Se der "nada",
  a pergunta continua aberta.
- **Os riscos que eu vejo:**
  - a espera de 15 a 40 segundos por rodada pode quebrar o ritmo;
  - um narrador escrevendo oito pessoas de uma vez pode achatar as vozes;
  - jogando sozinho, os outros sete são do narrador, então "saber a história do outro" mede o narrador,
    não uma conversa entre pessoas, como em 19/11;
  - as respostas das três perguntas do fim ficam no navegador de quem joga e só saem no arquivo da
    partida (*Baixar a partida*); para conferir estas previsões, quem jogou precisa mandar o arquivo.

## Arquivos

| arquivo | o que é |
|---|---|
| `index.html` | o jogo inteiro: o mundo, os prompts, a chamada ao modelo (bloco `motor`), a interface e a partida gravada |
| `ferramentas/gravar_demo.mjs` | joga uma partida sem navegador com o mesmo motor e embute a partida no `index.html` como demonstração (`node ferramentas/gravar_demo.mjs --chave-arquivo CAMINHO --embutir`); `--ensaio` testa o fluxo sem modelo |
| `ferramentas/jogar.mjs` | joga pelo terminal, rodada a rodada, com o mesmo motor e escolhas feitas à mão (`novo`, `rodada`, `escolher`, `desfecho`, `embutir`); a demonstração do `index.html` foi gravada assim, com a Sol |
| `ferramentas/testar_pagina.mjs` | joga a página num navegador sem janela, com um OpenRouter falso (`ferramentas/openrouter_falso.js`), sem rede e sem chave: 30 verificações, da partida inteira à retomada |
| `docs/tela-rodada.png` | a tela de uma rodada da partida gravada |
| `REGISTRO.md` | o que a turma fez, o que eu mudei por causa disso e o que decidi não mudar |
| `RELATORIO.md` | o relatório do experimento, das três versões até a resposta parcial |
| `historico/vesper-19-11.md` | o mundo completo, a análise do que deu errado e as 29 cenas de 19/11 na íntegra (colegas anonimizados) |
| `historico/notas-19-11.md` | os números da sessão de 19/11 |
| `historico/forja-19-11/` | o código da versão de 19/11 (Forja): servidor Python com fundação ao vivo, cenas por jogador e painel do professor |
| `.env.example` | o nome da variável da chave do OpenRouter, para as ferramentas de terminal |
| `PROCESSO.md` | como o projeto foi feito, etapa por etapa: o que pedi à IA, o que aceitei, o que recusei, as ferramentas e o custo |
| `RELATORIO-COMPLETO.md` | o relatório completo, escrito pela IA que acompanhou o projeto |
| `HANDOFF.md` e `AGENTS.md` | para outra IA continuar o projeto: premissas, como rodar, estado, próximos passos e o teste do handoff |
| `conversas/` | as conversas com o Claude Code que fizeram o projeto, limpas de dados pessoais (método em `conversas/LEIA-ME.md`) |
| `apresentacao/` | os slides de 19/11 (Forja) e de 10/12 (versão final), em PDF e HTML |
| `divulgacao/` | o texto para o grande público, a capa e as imagens com legendas |
