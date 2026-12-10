# PROCESSO — como o Vésper foi feito

**CIN0055 · Movimento 3 · Tema 8 · `yrv`**

O caminho do começo ao fim, etapa por etapa. Escrevi este texto com o Claude Code, na sessão de
10/12, a partir das conversas e dos arquivos. Cada afirmação aponta para a prova:

- **commits** pelo código curto (`157b01d`), que se abre com `git show 157b01d`;
- **arquivos** pelo caminho;
- **trechos de conversa** pela âncora da mensagem, com estas abreviações:

| abreviação | arquivo |
|---|---|
| **I** | [`conversas/2026-09-09_a_10-27-indice.md`](conversas/2026-09-09_a_10-27-indice.md), o índice de setembro e outubro |
| **F** | [`conversas/2026-11-18_19-forja.md`](conversas/2026-11-18_19-forja.md), 18 e 19/11 |
| **V** | [`conversas/2026-11-28_12-10-vesper.md`](conversas/2026-11-28_12-10-vesper.md), 28/11 e a manhã de 10/12 |
| **E** | [`conversas/2026-12-10-entrega-final.md`](conversas/2026-12-10-entrega-final.md), a tarde de 10/12 |

Assim, *F#m8* é a mensagem `m8` do arquivo F.

**O projeto nasceu fora do git.** De setembro a 10/12, o trabalho ficou em pastas no meu computador e
numa pasta do Google Drive (a da entrega de outubro). O repositório foi criado em 10/12, às 06h29, com
a versão final inteira num commit só (`157b01d`), inclusive o código de 19/11 em `historico/`. O que
veio antes está documentado pelas conversas e pelos arquivos de `historico/`. A partir de 10/12, cada
parte entrou num commit próprio.

**A "entrega atrasada" na página do experimento.** Quando salvei o link deste repositório na página
do experimento, em 10/12, ela respondeu: "Salvo — depois do seu prazo, então fica registrado como
entrega atrasada." O experimento foi entregue no prazo. O link da pasta do Drive foi salvo em 21/10
(*I*, linha de 21/10), antes do prazo de 26/10, 23h59, e o teste com a turma aconteceu na data
marcada, 27/10. A troca do Drive para o GitHub foi um pedido do professor, no anúncio da entrega final:
"Quem tem o experimento fora de um repositório, ou ainda não pôs o link na página, cria o repositório
e põe o link até a mesma data", isto é, até 13/12 (*E#m155*). A página de instruções da entrega dá o
Drive como exemplo: "fora de um repositório (numa pasta de Drive, por exemplo)" (*E#m159*). A página
do experimento compara a data de cada salvamento com o prazo do teste, por isso a troca aparece como
atraso.

---

## Etapa 0 · O mapa de futuro (09 a 17/09, movimento 2)

Esta etapa é anterior ao movimento 3, mas é dela que vem a pergunta.

1. **O que eu queria:** construir a skill de futurização da Atividade 03 e, com ela, o mapa de futuro
   do tema 8, para apresentar em 17/09.
2. **O que pedi, e a quem:** ao Claude Code (Claude Opus 5), na sessão de setembro e outubro (I, 09/09
   a 17/09).
3. **O que saiu:** a skill `futurizacao-yrv` e o mapa de futuro. Nenhum dos dois está neste
   repositório: foram entregues à parte. Do mapa vêm os dois efeitos que o experimento testa,
   **e2.1.1** (com ficção sob medida, a conversa sobre a obra perde o referente comum) e **e2.2.1**
   (o objeto comum volta como especificação reproduzível).
4. **O que aceitei:** a estrutura do mapa e os efeitos.
5. **O que recusei ou mudei:** três vezes o visual das páginas, e uma vez o conteúdo. O mapa descrevia
   um experimento que eu não tinha escolhido, e saiu. Também rejeitei uma crítica da IA ao efeito e2.1
   (I, 16/09 e 17/09).
6. **Como conferi:** contra o formato do documento pedido no site (I, 16/09).
7. **Onde travou:** a pasta do Drive ficou bloqueada para edição depois de entregue pelo Classroom
   (I, 16/09). Entreguei assim mesmo.

## Etapa 1 · As ideias (24/09)

1. **O que eu queria:** três ideias de experimento para o tema 8.
2. **O que pedi, e a quem:** ao Claude Code (Claude Opus 5), colando o anúncio do grupo (I, 24/09).
3. **O que saiu:** as ideias A, B e C, e depois uma D.
4. **O que aceitei:** a D, que virou o experimento de outubro.
5. **O que recusei ou mudei:** a parte do meu universo de ficção que a IA sugeriu usar, por complexa
   demais. Também questionei uma promessa vaga: *"verificador automático marca as contradições, easier
   said than done"* (I, 24/09).
6. **Como conferi:** lendo e discutindo cada ideia na conversa.
7. **Onde travou:** em nada que eu lembre. O documento das ideias não está aqui porque cita o universo.

## Etapa 2 · O experimento de outubro (20 a 27/10)

1. **O que eu queria:** medir quanto chão comum uma história gerada precisa para que duas pessoas,
   cada uma com a sua versão, consigam conversar sobre ela: o mesmo texto, o mesmo enredo ou só o
   mesmo mundo.
2. **O que pedi, e a quem:** ao Claude Code (Claude Opus 5, com contexto de 1 milhão de tokens): escolher
   um trecho do meu universo, traduzir os nomes, gerar 11 histórias em três arranjos de chão comum e
   montar a página do teste e uma introdução curta (I, 20/10 e 21/10).
3. **O que saiu:** os 11 textos, um resumo do mundo, a página e o deck de 21/10.
4. **O que aceitei:** os três arranjos e a página. Os textos, só depois de muito retrabalho.
5. **O que recusei ou mudei** (I, 20/10):
   - a prosa: *"The text itself is terrible, no offense."* Daí saiu o método de escolher entre duas
     frases por vez, como numa consulta de oftalmologista, que usei de novo em novembro (F#m16);
   - eu mesmo reescrevi o primeiro texto, para a IA aprender o estilo a partir da comparação;
   - a tradução literal dos nomes;
   - erros de cânone em idades e em geografia;
   - um mesmo grupo chamado de dois jeitos em dois textos;
   - um trecho que eu tinha cortado e que a IA não viu (*"I didn't, I cut off that part"*).
6. **Como conferi:** li todos os textos e corrigi o que não batia com o universo. Antes do teste, pedi
   a confirmação de que a página servida não levava o material privado (I, 26/10).
7. **Onde travou:** na qualidade do texto, que tomou a maior parte do tempo de 20/10.

**No teste de 27/10**, o resumo do mundo prendeu mais que as histórias (`REGISTRO.md`, parte 1). Foi
assim que eu repassei o retorno à IA em 18/11: *"The lore (…) was more gripping than the narrative
itself, probably because it was human-edited and vetted"* (F#m2). Nem o experimento nem a conversa
estão publicados, porque o universo é inédito (ver o índice I).

## Etapa 3 · O Forja (18 e 19/11)

1. **O que eu queria:** um experimento de 30 minutos, remoto, para a apresentação final de 19/11
   (F#m1).
2. **O que pedi, e a quem:** ao Claude Code (Claude Opus 5.5).
3. **O que a IA propôs, e o que eu fiz com isso:**
   - **Repetir outubro adaptado.** A IA perguntou se o experimento final seria o de outubro adaptado,
     e marcou essa opção como recomendada (F#m2). Respondi que queria *"the implementation of the
     system we're seeking, generative storylines for users. Bespoke stories"*. Escolhi "coautoria em
     capítulos".
   - **Recusa 1, o ritmo.** Interrompi as perguntas seguintes e mudei a direção: *"In 30 minutes,
     nobody will get into any story. How about we make people's stories interact? (…) Click a few
     buttons, at most type a phrase or two"* (F#m4). A IA guardou isso como regra de projeto (F#m5).
   - **Recusa 2, o cânone.** Recusei começar de um cânone pronto e, sobretudo, de qualquer coisa do
     meu universo: *"The canon and the scenario should be entirely new and generated at an instance
     (…) No [universo autoral], as this project will be made available"* (F#m8). Desde então essa
     regra vale para tudo (F#m9; `HANDOFF.md`, premissa 1).
   - **A forma.** Entre as duas propostas, escolhi feeds próprios que se cruzam, com o mundo fundado
     pela turma, e o OpenRouter como provedor (F#m9 e F#m10).
4. **O que saiu:** o **Forja** (`historico/forja-19-11/`). Um servidor em Python, sem dependências, com
   a fundação do mundo por votos e frases, um portão que confere se toda contribuição entrou numa lei,
   cenas por jogador que se cruzam, ecos, eventos com hora marcada, um painel para o professor e um
   simulador de robôs (F#m11 a F#m24). Também saíram os slides (F#m25 a F#m31 e F#m61 a F#m63) e o
   pacote para levar no notebook (F#m64 a F#m66).
5. **O que aceitei, e por quê:**
   - o estilo das cenas, escolhido por pares de amostras: terceira pessoa, no passado, e a mais cheia
     das duas amostras de tamanho (F#m16);
   - duas ideias de um repositório público que pedi para a IA avaliar (F#m53). Ela não trouxe código,
     porque o repositório não tem licença, mas trouxe a ideia de um juiz cego da prosa, que ficou para
     "mais um semestre" (F#m56; `RELATORIO.md`, seção 9).
6. **O que recusei ou corrigi:**
   - os slides tinham de ficar locais, sem publicar (F#m25);
   - a IA supôs que haveria um relatório na apresentação. Perguntei, ela foi ao site e tirou o
     relatório do roteiro (F#m56, F#m57, F#m63);
   - eu tinha dito "5 minutos de apresentação e 30 de experimento". A IA viu no site que eram 30
     minutos no total e perguntou antes de seguir (F#m60).
7. **Como conferi:**
   - ensaio com 24 robôs, sem modelo (F#m22);
   - teste com o modelo de verdade na véspera (F#m36 a F#m49). Ele achou o defeito que teria
     derrubado a sessão: o modelo gastava o limite de tokens pensando e devolvia a resposta vazia. A
     correção foi desligar ou reduzir o raciocínio em cada chamada, dar mais limite e repetir sozinho
     com mais espaço (F#m39 a F#m41 e F#m49). O Haiku passava do tamanho das cenas, e ganhou uma
     referência concreta de comprimento (F#m42). Depois disso, uma sessão inteira com 10 robôs e o
     modelo de verdade rodou sem nenhuma falha, com cenas de 2,2 s na mediana. Os testes daquele dia
     custaram US$ 0,36 (F#m49).
8. **Onde travou:** a chave do OpenRouter só chegou às 20h de 18/11 (F#m32 a F#m35), e o defeito acima
   só apareceu com ela.

**A sessão de 19/11.** Jogaram três colegas e eu. Os números estão no `REGISTRO.md` e em
`historico/notas-19-11.md`. Mandei os registros da sessão para a IA analisar (F#m71 a F#m74) e
repassei o retorno do professor: faltou uma divisão clara de papéis (F#m75). Depois dei a minha
leitura, *"I enjoyed the setting (…) However, as we saw the story is incoherent"* (F#m78), e pedi a
análise da história cena por cena. Ela virou `historico/vesper-19-11.md`, com os 12 mecanismos do que
deu errado (F#m79 a F#m81).

## Etapa 4 · O Vésper, a versão final (28/11 e 10/12)

1. **O que eu queria:** a versão final, com o que aprendi em 19/11. Em 28/11 conferi o prazo (V#m82 a
   V#m84). Comecei em 10/12, às 02h57: *"let's adapt the Vesper experiment into its final form"*
   (V#m85).
2. **O que pedi, e a quem:** ao Claude Code (Claude Opus 5.5). Ele perguntou quatro coisas, e eu
   escolhi: jogo por rodadas com Vésper fixo; página estática com a chave de quem joga; repositório
   novo no GitHub; e, no escopo do dia, REGISTRO, README, relatório e uma apresentação de 5 minutos
   (V#m86).
3. **O que saiu:**
   - o jogo inteiro num `index.html`, com o motor separado da interface (V#m87);
   - uma ferramenta de Node que joga com o mesmo motor (V#m88);
   - em paralelo, um *fork* do Claude escreveu os rascunhos do `REGISTRO.md`, do `RELATORIO.md`, das
     cópias anonimizadas de `historico/` e dos slides ([`conversas/subagentes/agent-a565c97b8831d3fcd.md`](conversas/subagentes/agent-a565c97b8831d3fcd.md)).
     A conversa principal revisou tudo contra o jogo (V#m91);
   - tudo junto entrou no primeiro commit (`157b01d`).
4. **O que aceitei, e por quê:** o cartão de papel, as rodadas, o narrador único e o arco fixo. Cada
   um responde a uma observação de 19/11 (`REGISTRO.md`, parte 2).
5. **O que recusei ou mudei:**
   - **Recusa 3, o jogo em grupo.** A IA tinha feito um jogo para a turma jogar junta num aparelho
     só e ofereceu um modo "sala" para sessões ao vivo (V#m95). Recusei: *"This version doesn't make
     sense. I don't think we're going to use it in the class, live. It should be live for others to use
     by themselves remotely, publicly"* (V#m96). O jogo virou solo antes de tudo, e o modo sala saiu
     (V#m97 a V#m101).
   - **O que faltava:** perguntei pelos números do jogador no fim (V#m102). Não existiam, e viraram
     "a sua noite" (V#m103 a V#m107).
   - **A minha visão contra o que foi feito:** colei o que eu tinha em mente, *"adversarial
     interactive fiction, vesper becomes canon, each player receives its character (…) The machine then
     narrates as each player does something, conciliating things"*. A IA mostrou, ponto a ponto, onde
     cada parte estava no jogo (V#m108 e V#m113).
   - **Correção da própria IA:** o laço que esperava a chave nova repetia a chamada depois de qualquer
     erro, inclusive os que gastam crédito. A própria IA parou o laço e o refez (V#m123).
6. **Como conferi:**
   - **Uma partida de verdade.** Pedi que a IA jogasse no meu lugar, com a mesma personagem de 19/11,
     tomando todas as decisões (V#m117 e V#m118). Ela jogou a Sol lendo cada cena (V#m119 a V#m136).
     O resultado:
     - ninguém esteve em dois lugares;
     - a escolha escrita na rodada 3 virou a manchete da rodada 4;
     - o clímax juntou dois pares rivais;
     - 7 chamadas, US$ 0,1552, cerca de 8 s por rodada;
     - três deslizes, listados no `RELATORIO.md`.

     Essa partida é a demonstração do jogo.
   - **Os slides** (V#m137 a V#m141). Antes dos prints, a IA conferiu contra os dados de 19/11 o que o
     slide 4 dizia sobre as cenas daquele dia e ajustou o texto: cada cena saía em ~2 s, mas gerada
     sozinha (V#m139).
   - **Prints** de cada tela, no tamanho de celular.
7. **Onde travou:**
   - a chave antiga tinha expirado. A primeira tentativa com a nova deu "User not found", porque o
     arquivo foi lido no meio do salvamento (V#m122 a V#m128);
   - o GitHub Pages num repositório privado só funciona na conta Pro. Eu tenho, e o repositório ficou
     privado com o site público (V#m142 a V#m148);
   - o REGISTRO apontava para o repositório privado, que dava 404 para os outros. Saiu o link
     (`223fb95`; V#m149 a V#m151).

## Etapa 5 · A entrega final (10/12, à tarde)

1. **O que eu queria:** a entrega do movimento 3, no repositório do experimento (E#m155).
2. **O que pedi, e a quem:** ao Claude Code (Claude Opus 5.5). Primeiro os documentos, depois o
   repositório público, e eu troco o link na página do experimento (E#m157 e E#m160). A página
   registrou a troca como atraso; ver a nota sobre a "entrega atrasada", no começo.
3. **O que saiu, um commit por parte:**
   - a chave pela variável de ambiente e o `.env.example` (`13d4070`);
   - as conversas limpas (`f368471`);
   - as apresentações em PDF (`36aa6ce`);
   - o `HANDOFF.md` e o `AGENTS.md` (`ddf30d7`);
   - uma correção visual no jogo, achada nos prints (`c344d05`);
   - a divulgação (`fba974a`);
   - este `PROCESSO.md` (`7ff9df2`), o `RELATORIO-COMPLETO.md` (`1656f39`) e o README atualizado
     (`eac991b`);
   - a correção de um defeito do jogo achado no teste do handoff (`d86ff11`), e o teste em si, no
     `HANDOFF.md`.
4. **O que aceitei:**
   - as escolhas que a IA fez sozinha depois que interrompi as perguntas dela (E#m156). Confirmei
     depois que a sessão de setembro e outubro sai só como índice, porque o meu universo aparece nela
     inteira, e que não usei outra IA no movimento 3, pelo que me lembro. A divulgação, que ela
     deixou sem assinatura, assinei como `yrv`;
   - o teste automático que a IA do teste do handoff escreveu, que virou `ferramentas/testar_pagina.mjs`.
5. **O que recusei ou mudei:** a IA abriu quatro perguntas de uma vez, sobre o repositório público,
   as conversas de outubro, outras IAs e a assinatura. Interrompi, porque antes queria resolver o link
   da página (E#m156 e E#m157).
6. **Como conferi:**
   - busca automática nas conversas por e-mails, telefones, chaves, nomes de colegas, links privados e
     termos do universo, repetida até zerar (`conversas/LEIA-ME.md`);
   - o teste do handoff com uma IA sem contexto, que achou um defeito real no jogo: retomar uma
     partida sem a chave lembrada começava outra e apagava a salva. Foi corrigido, e o teste dela,
     adaptado, passa nas 30 verificações (`d86ff11`; `HANDOFF.md`, seção "Teste do handoff").
7. **Onde travou:** nas conversas. Os registros têm o que entrou no contexto da IA, inclusive o meu
   universo, dados de colegas e textos colados do grupo. Publicar o arquivo bruto do Claude Code
   estava fora de questão, e a limpeza levou mais tempo que qualquer outra parte. Um apelido de
   colega ainda passou pela busca por palavra inteira, escondido numa expressão regular. Uma última
   busca, por trecho de palavra, o achou, e os commits da tarde, que ainda não tinham sido
   publicados, foram reescritos para tirá-lo antes de o repositório abrir. Com o repositório já
   aberto, pedi uma releitura atrás de comentários pessoais sem relação com o projeto. Os que
   apareceram saíram, e o histórico foi reescrito de novo para que não ficassem nos commits.

---

## Ferramentas e custo

| ferramenta | para quê | pago? | quanto |
|---|---|---|---|
| **Claude Code**, com Claude Opus 5 (inclusive a versão de 1 milhão de tokens), Claude Opus 5.5 e Claude Haiku 4.5 e 5.5 | tudo: mapa, ideias, os três experimentos, os documentos | sim, pelo plano Team do Claude: um assento premium e dois padrão | O Claude Code registra o custo equivalente de API: cerca de **US$ 289** na sessão de setembro e outubro; na de novembro e dezembro, o último registro mostra cerca de **US$ 43**, e não sei se ele soma a sessão inteira ou só a última retomada. Não é o que foi cobrado: o plano Team é pago por assento. |
| **OpenRouter**, com Claude Sonnet 5.5 e Claude Haiku 5.5 | o modelo que escreve o jogo | sim, crédito pré-pago (duas chaves com limite de US$ 7,50) | testes de 18/11: US$ 0,36 (F#m49). Sessão de 19/11: não está registrado; a estimativa da véspera era de menos de US$ 0,30 (F#m49). Partida gravada de 10/12: US$ 0,1552. |
| **GitHub**, conta Pro | o repositório e o GitHub Pages | o plano Pro (a forma de pagamento não está registrada) | — |
| Microsoft Edge sem janela, Node 20, Python 3 | prints, ferramentas do jogo, o servidor do Forja | não | — |

**Cota:** nas conversas não há registro de a cota do Claude Code ter acabado. **Tempo:** o trabalho
com a IA se concentrou em nove dias entre 09/09 e 27/10, em 18 e 19/11 e em 10/12 (I, F, V e E).

## O que não foi para a IA, e o que foi sem dever

- **A chave do OpenRouter não foi.** Ficou num arquivo que as ferramentas leem. A IA conferiu só se o
  arquivo existia, a data dele e o formato da chave, sem nunca imprimi-la (V#m89, V#m122 a V#m128). Os
  scripts também nunca imprimem a chave.
- **Os registros de quem jogou foram.** Os registros da sessão de 19/11, com os apelidos dos colegas e
  cada escolha, foram lidos pela IA para a análise (F#m71 a F#m81). Os colegas jogaram sabendo que as
  cenas eram geradas por IA. Antes de publicar, os apelidos viraram J1, J2 e J3, em `historico/` e nas
  conversas.
- **O meu universo de ficção foi, de propósito, em outubro**, como material para gerar as histórias.
  Ele não está publicado aqui. Em 18/11 a IA voltou a ler a pasta de outubro e propôs reaproveitá-la, e
  eu recusei (F#m2 e F#m8).
- **Foram sem dever:**
  - o telefone de uma pessoa do grupo da turma, num print colado (V#m108);
  - os logins e repositórios de outros alunos, em textos colados do site (F#m60, E#m157);
  - o meu e-mail, que aparece no ambiente do Claude Code.

  Tudo isso está mascarado nas conversas publicadas.
- **Senhas:** nenhuma foi usada no projeto.

## Desafios

- **Fazer histórias individuais virarem uma.** É a pergunta, e foi o mais difícil. Em 19/11 cada cena
  era coerente sozinha e incoerente com as outras. A resposta da versão final, um narrador que vê
  todos, ainda é aposta.
- **Ter construído outubro sobre um universo privado.** Isso deixou o experimento de outubro e a
  conversa inteira de fora da entrega pública, e cada documento depois teve de ser conferido contra
  vazamentos. Faria de novo o teste, mas com um mundo público desde o começo.
- **A prosa da IA.** Em outubro, a prosa ficou ruim até eu ensinar o estilo por pares de amostras.
- **O tempo.** O Forja foi construído em um dia, e a versão final em uma madrugada. O teste com o modelo
  de verdade só veio na véspera, e foi ele que salvou a sessão de 19/11.
- **Testar o caminho que ninguém fez.** O defeito da retomada passou pela partida gravada, pelos
  prints e pela apresentação. Só apareceu quando outra IA, sem contexto, jogou a página com uma
  chave colada e recarregou a aba no meio.
- **Ninguém de fora jogou a versão final.** A turma acabou antes dela, e só eu joguei, uma partida, na
  apresentação. Eu marcaria uma sessão de teste antes da última aula.
- **O que eu faria diferente:** git desde o primeiro dia; um mundo público desde o começo; teste com o
  modelo de verdade antes de qualquer slide.

## O que eu ainda não sei

- **Se o Vésper funciona com pessoas.** A partida gravada foi jogada por uma IA, e a única outra foi a
  minha, na apresentação.
- **Se a retomada funciona com uma chave de verdade.** Na apresentação de 10/12, joguei uma partida
  no GitHub Pages com a minha chave, e ela funcionou; o OpenRouter lista as chamadas sob o app
  "Vesper", de undecillion.github.io. Mas era a versão da manhã, antes da correção da retomada.
  Fechar a aba no meio e continuar só foi conferido com um OpenRouter falso
  (`ferramentas/testar_pagina.mjs`; `HANDOFF.md`, estado atual).
- **Se jogar sozinho mede a pergunta.** Sozinho, os outros sete são do narrador, então "saber a
  história do outro" mede o narrador, não uma conversa entre pessoas.
- **O que fez a diferença:** os papéis na tela ou o narrador único. As duas mudanças entraram juntas,
  e só um sorteio entre condições separaria as causas.
- **Se um narrador para oito achata as vozes.** Não foi medido.
- **O quanto confio na resposta:** pouco. Ela se apoia numa sessão com três colegas e numa partida
  jogada por IA. O que tenho é uma hipótese bem motivada, não um resultado.
