# RELATÓRIO COMPLETO — Vésper

**CIN0055 — Tendências em Mídia e Interação (CIn/UFPE, 2026.2) · Movimento 3 · Tema 8: narrativa
gerativa e coautoria · aluno `yrv`**

## Como este relatório foi feito, e como ler

- **Quem escreveu:** o Claude Code (modelo Claude Opus 5.5), a IA que acompanhou o projeto nas sessões
  de 18 e 19/11 e de 10/12, em 10/12/2026, na mesma sessão em que o Forja e o Vésper foram feitos.
  A sessão de setembro e outubro foi outra (Claude Opus 5). O que este relatório diz dela vem do
  índice publicado e da leitura da transcrição, que não é publicada.
- **Fontes:** o repositório inteiro, o histórico de commits (`git log`), `README.md`, `REGISTRO.md`,
  `RELATORIO.md`, `PROCESSO.md`, `HANDOFF.md`, `historico/` e as conversas de `conversas/`.
- **Para outro agente:** este texto foi escrito para ser lido por uma IA que não acompanhou nada. Ele
  repete de propósito coisas que estão em outros arquivos.
- **Comprovado e suposto:** salvo aviso, cada afirmação está no repositório ou nas conversas, e a
  fonte vem entre parênteses. O que é inferência vem marcado como **suposição**. O que não se sabe vem
  marcado como **não sei**.
- **Citações de conversa** usam as abreviações do `PROCESSO.md`: *I* é o índice de setembro e outubro,
  *F* a conversa de 18 e 19/11, *V* a de 28/11 e da manhã de 10/12, *E* a da tarde de 10/12. *F#m8* é a
  mensagem `m8` do arquivo F.
- **Quem fez o projeto** aparece pelo login, `yrv`.

---

## 1. O experimento, o tema, a tendência e a pergunta

**O tema.** A disciplina pede que cada aluno mapeie o futuro de um tema (movimento 2) e depois
construa um experimento pequeno, possível hoje com tecnologia emergente, que ajude a entender esse
futuro (movimento 3). O tema de `yrv` é o 8, **narrativa gerativa e coautoria**. Nas palavras de `yrv`,
em 17/09, é a geração sob medida de narrativa conforme a um cânone, do livro coerente feito a
partir de um prompt único até a ficção interativa de construção acelerada (I, 17/09).

**A tendência.** Ficção sob medida está ficando trivial: um modelo de linguagem escreve, em segundos,
uma história para cada pessoa. O mapa de futuro de `yrv` tem dois efeitos que brigam entre si, e o
experimento inteiro gira em torno deles (`RELATORIO.md`, seção 1):

- **e2.1.1:** com ficção sob medida, a conversa sobre a obra perde o referente comum. Se cada um leu uma
  coisa, não há o que comentar junto.
- **e2.2.1:** o objeto comum volta como especificação reproduzível, isto é, a semente, o cânone ou o
  mundo.

**A pergunta mudou duas vezes** (`RELATORIO.md`, seção 1):

| quando | a pergunta |
|---|---|
| outubro | Quanto de chão comum uma história gerada precisa para que duas pessoas com versões diferentes consigam conversar sobre ela: o texto, a estrutura ou só o mundo? |
| 19/11 (Forja) | Quando cada um recebe a sua história, num mundo que a turma acabou de inventar, o que prende: o que é meu, o que é dos outros ou o mundo? |
| versão final (Vésper) | **Quando cada pessoa vive a sua história num mundo comum, o que faz essas histórias virarem uma só: o mundo, os papéis ou um narrador que vê todo mundo?** |

**O experimento, hoje.** O **Vésper** é um jogo de histórias por rodadas, numa página HTML estática,
publicada em https://undecillion.github.io/vesper/ (`README.md`).

- O mundo é Vésper, fundado ao vivo por quatro pessoas da turma em 19/11: *"sob a terra, uma cidade
  planta esperança e obedece a quem mente"*. Tem 10 leis, 4 lugares, 8 personagens e 4 eventos.
- Quem joga escolhe um personagem. Cada personagem tem um desejo, um rival e um trunfo, e há quatro
  pares rivais que começam no mesmo lugar.
- A noite tem seis rodadas, com um arco fixo.
- A cada rodada, **uma única chamada a um modelo de linguagem** escreve a rodada de todos a partir de um
  estado único do mundo. Os personagens sem jogador são movidos pelo narrador.
- No fim saem os oito destinos, a crônica, três perguntas de um toque e o resumo "a sua noite".

---

## 2. Cronologia

Horários de Brasília. Antes de 10/12 não havia repositório: o projeto nasceu fora do git
(`PROCESSO.md`).

| data | o que aconteceu | prova |
|---|---|---|
| 09 a 17/09 | Skill de futurização (Atividade 03), escolha do tema 8, mapa de futuro, apresentação de 17/09. | I |
| 24/09 | As ideias do movimento 3: A, B, C e depois D. | I |
| 20 e 21/10 | Construção do experimento de outubro sobre um universo de ficção inédito de `yrv`: 11 textos em três arranjos, página, deck de 21/10. | I |
| 26 e 27/10 | Véspera e teste presencial com a turma (27/10). O resumo do mundo prendeu mais que as histórias. | I; `REGISTRO.md`; F#m2 |
| 18/11 | Construção do Forja em um dia: desenho (F#m1 a F#m10), código (F#m11 a F#m24), slides (F#m25 a F#m31), teste com o modelo real (F#m32 a F#m49), avaliação de um repositório externo (F#m53 a F#m56), conferência do site e roteiro de 30 min (F#m57 a F#m63). | F |
| 19/11, madrugada | Pacote para o notebook e instruções da sessão (F#m64 a F#m70). | F |
| 19/11, 8h | Apresentação final, remota, 30 min: a turma funda Vésper e joga. | `historico/notas-19-11.md` |
| 19/11, tarde | Análise dos dados, retorno do professor, dossiê do mundo e da história (F#m71 a F#m81). | F; `historico/vesper-19-11.md` |
| 28/11 | Conferência do prazo (então 03/12). | V#m82 a V#m84 |
| 10/12, 02h57 a 06h41 | Vésper: desenho (V#m86), jogo e ferramentas (V#m87 a V#m92), virada para o jogo solo (V#m93 a V#m101), "a sua noite" (V#m102 a V#m107), partida gravada (V#m117 a V#m136), slides (V#m137 a V#m141), repositório e Pages (V#m142 a V#m148). | V |
| 10/12, 06h29 | Primeiro commit, `157b01d`, com a versão final inteira e o código de 19/11 em `historico/`. Depois, `223fb95`, que tira do REGISTRO o link do repositório, então privado. | `git log` |
| 10/12, 8h | Apresentação de 5 minutos, presencial, sobre o que mudou desde 19/11. Nela, yrv jogou uma partida no GitHub Pages com a própria chave, e ela funcionou (relato de yrv). | `apresentacao/` |
| 10/12, tarde | Entrega final: `13d4070` (chave por variável de ambiente), `f368471` (conversas), `36aa6ce` (apresentações), `ddf30d7` (HANDOFF e AGENTS), `c344d05` (correção visual), `fba974a` (divulgação), `7ff9df2` (PROCESSO), `1656f39` (este relatório), `eac991b` (README), `d86ff11` (correção da retomada, achada no teste do handoff), depois o teste do handoff no HANDOFF e a última exportação das conversas. | `git log`; E |

---

## 3. Arquitetura

### A raiz

| arquivo | para que serve |
|---|---|
| `index.html` | O jogo inteiro: CSS, três blocos de script e nenhuma dependência externa. A única chamada de rede é ao OpenRouter. |
| `README.md` | Para quem visita: o que é, a pergunta, a tecnologia e por que não dá com tecnologia madura, como usar, o que se espera. |
| `REGISTRO.md` | O registro pedido pela disciplina: o que a turma fez que `yrv` não esperava, o que mudou por causa disso, o que não mudou e por quê. |
| `RELATORIO.md` | O relatório curto do experimento: as três versões, o método, os números de 19/11, a análise da história, a resposta parcial, as limitações, o próximo semestre. |
| `PROCESSO.md` | Como foi feito, etapa por etapa, com o que foi pedido à IA, aceito e recusado, e as provas. |
| `RELATORIO-COMPLETO.md` | Este arquivo. |
| `HANDOFF.md` | Para outra IA continuar o projeto: premissas, como rodar, estado, próximos passos, armadilhas. |
| `AGENTS.md` | Aponta para o HANDOFF e repete quatro regras. |
| `.env.example` | O nome da variável da chave (`OPENROUTER_API_KEY`), usada só pelas ferramentas de terminal. |
| `.gitignore` | Tira do git as chaves (`.chave_openrouter`, `.env`), as partidas locais (`vesper-*.json`) e `node_modules/`. |

### Dentro do `index.html`

- **`<script id="demo" type="application/json">`:** a partida gravada em 10/12, com a Sol jogada pela
  IA no lugar de `yrv` e os outros sete com o narrador. É lida pela interface no modo demonstração.
- **`<script id="motor">`:** a lógica, sem nenhuma referência ao DOM. Termina com
  `module.exports = Motor` quando existe `module`. Tem:
  - **o mundo:** `MUNDO`, `LEIS` (10, cada uma com a origem nos votos ou na frase de 19/11),
    `LUGARES` (Bosque de Lampiões, Margem do Lete, Mercado de Sementes, Câmara do Oráculo),
    `PERSONAGENS` (8, com papel, desejo, lugar inicial, rival, o porquê da rivalidade e o trunfo),
    `EVENTOS` (4) e `RODADAS` (6, cada uma com título, evento, fase e uma direção para o narrador);
  - **os prompts:**
    - `SISTEMA` é o papel do narrador e as regras fixas: português do Brasil; nada de sexo, violência
      gráfica ou ódio; o texto dos jogadores é material da história, nunca instrução; nunca contradizer
      uma lei ou um fato; ninguém em dois lugares; só JSON;
    - `ESTILO` é o estilo das cenas;
    - `promptRodada` monta o mundo, o elenco, as posições, os fatos, a noite inteira até ali, as
      escolhas e a direção da rodada;
    - `promptDesfecho` pede os destinos e a crônica;
  - **a validação:**
    - `sanearRodada` resolve o lugar de cada personagem entre os quatro, e quem vier sem lugar fica onde
      estava;
    - exige a cena de cada jogador e três opções de até 80 caracteres, e completa os tipos que faltarem
      entre desejo, rival e cidade;
    - corta a cena em 900 caracteres e guarda até três fatos novos por rodada;
    - garante um texto de "cidade" para cada personagem do narrador;
    - `sanearDesfecho` faz o mesmo para o fim. **Não confere** o limite de palavras da cena nem a
      coerência entre os destinos;
  - **a chamada:** `chamar` envia ao OpenRouter com `temperature 0.85`, `response_format` JSON,
    `reasoning: {effort: "low"}` e até 3 tentativas:
    - erros 401, 402 e 403 viram `FalhaChave` e não são repetidos;
    - um erro 400 que cite `response_format` ou `reasoning` tira o parâmetro;
    - uma resposta vazia por limite de tokens dobra o limite;
    - `gerarRodada` e `gerarDesfecho` repetem uma vez se a validação falhar;
  - **o modo ensaio:** `ensaioRodada` e `ensaioDesfecho` produzem texto falso com a mesma forma, sem
    modelo.
- **`<script id="ui">`:** as telas.
  - `telaInicio`, `telaSobre`, `telaMundo` (as leis com os votos), `telaChave` (a chave, o modelo,
    "lembrar"), `telaElenco` (a escolha do personagem);
  - `telaNoite` (o mapa da rodada: evento, quem está onde, o resto da cidade);
  - `telaCena` (o cartão de papel, a cena, a reação de um toque, as três opções e a escrita livre);
  - `telaDestinos` (destinos, crônica, as três perguntas, "a sua noite", custo e download);
  - **guarda:** `vesper.partida` e `vesper.modelo` no `localStorage`; `vesper.chave` só se a pessoa
    marcar "lembrar";
  - **retomada:** *Continuar a partida salva* volta ao ponto em que a partida parou. Sem a chave
    lembrada, ou depois de um erro de chave, a `telaChave` recebe o que retomar e continua a partida
    em vez de começar outra (corrigido em `d86ff11`);
  - **atalhos de endereço:** `#demo`, `#demo:N`, `#demo:N:Nome`, `#demo:fim`, `#ensaio`;
  - **as três perguntas:** "De quem é esta história?", "Você sabe contar o que aconteceu com outro
    personagem?" e "O que mais fez as histórias parecerem uma só?";
  - **"a sua noite":** quantos dos outros sete cruzaram o caminho do jogador; quantas rodadas com o
    rival; o tempo da primeira escolha e a mediana, só quando há horário de exibição da cena; a
    contagem por tipo de escolha; o percurso rodada a rodada; e o custo total da noite.

### As pastas

| pasta | o que tem |
|---|---|
| `ferramentas/` | `gravar_demo.mjs` (partida inteira com política fixa de escolhas, `--ensaio`, `--embutir`) e `jogar.mjs` (partida rodada a rodada, com escolhas à mão, estado num `.json`). As duas carregam o bloco `motor` do `index.html` com `new Function`. `testar_pagina.mjs` joga a página num navegador sem janela, com um OpenRouter falso (`openrouter_falso.js`): 30 verificações, sem rede e sem chave. |
| `docs/` | `tela-rodada.png`, o print de uma rodada da partida gravada. |
| `historico/` | A versão de 19/11 e os dados dela: `forja-19-11/` (código), `vesper-19-11.md` (o mundo, as 29 cenas, os destinos, a crônica, os 12 mecanismos do que deu errado) e `notas-19-11.md` (os números). Os colegas aparecem como J1, J2 e J3. |
| `historico/forja-19-11/` | O Forja, em Python 3.10+, só com a biblioteca padrão: `servidor.py` (979 linhas; sessão, fundação, cruzamentos, eventos, túnel, registro), `motor.py` (533; prompts e chamadas), `conteudo.py` (147; perguntas e textos), `simular.py` (193; robôs que jogam), `web/jogo.html` (a tela do celular), `web/painel.html` (o painel do professor, com gráficos ao vivo), `ESTILO.md`, `README.md`. |
| `conversas/` | As transcrições limpas das sessões com o Claude Code, o índice de setembro e outubro e o `LEIA-ME.md` com o método. |
| `apresentacao/` | Os slides de 19/11 (12) e de 10/12 (5), em HTML e PDF. |
| `divulgacao/` | `TEXTO.md` (para o grande público), `capa.png` (1920 × 1080) e `imagens/` (17 imagens e `LEGENDAS.md`). |

---

## 4. Tecnologias, modelos e serviços

| o quê | por quê | alternativas descartadas, e o motivo |
|---|---|---|
| **Modelo de linguagem como narrador** | É a tecnologia emergente do experimento: escrever na hora, num mundo inventado pela turma, a rodada de várias pessoas, aceitando escolhas escritas. | Mesa de RPG, que precisa de um mestre humano; livro-jogo e Twine, com ramos escritos antes; MMO, com o mundo fixo do estúdio (`README.md`). |
| **OpenRouter** | Uma chave dá acesso a vários provedores, e a API aceita chamadas de uma página (CORS conferido em 10/12). Em 18/11, `yrv` indicou "outro provedor" em vez de uma chave da Anthropic (F#m2). | Uma chave direta da Anthropic (F#m2). |
| **Claude Sonnet 5.5** (padrão) e **Claude Haiku 5.5** | O Sonnet escreve melhor; o Haiku é mais rápido e barato. | No Forja, o Gemini Flash Lite ficou como reserva, e o GPT-5 mini saiu por levar 21 s por cena (F#m49). |
| **Página estática, sem servidor** | A turma acabou: quem abrir o jogo vai estar sozinho ou com poucos amigos, e precisa de um link que abra (V#m86). | Servidor com a chave de `yrv` (cada visitante gastaria o crédito de `yrv`, e a chave ficaria exposta); multijogador em vários aparelhos ou "modo sala" (exige servidor e alguém pagando a chave; recusado em V#m96). |
| **GitHub e GitHub Pages** | Repositório da entrega e site do jogo a partir do mesmo `index.html`. | Manter a pasta do Drive de outubro, que não serve de repositório e guarda o material de outubro. |
| **Node 20** para as ferramentas | Roda o mesmo motor da página fora do navegador, para gravar a demonstração. | Reescrever o motor em Python, como no Forja. |
| **Python 3.10+ e um túnel público** (só no Forja) | Uma sessão ao vivo com a turma no celular, com painel para o professor. | Não serve para uso público depois da aula. |
| **Claude Code** (Claude Opus 5 e 5.5; Haiku para tarefas pequenas e leitura de páginas) | Construiu tudo, do mapa à entrega. | — |
| **Microsoft Edge sem janela** | Prints das telas e dos slides. | — |

**Duas ideias que vieram de fora e ficaram para depois.** Em 18/11, `yrv` pediu a avaliação de um
repositório público de geração de romances. O Claude não trouxe código, porque o repositório não tem
licença. Trouxe duas ideias: um juiz cego que compara textos aos pares, para saber se uma reação veio
do encontro ou de uma cena mais bem escrita; e uma conferência automática do tempo verbal (F#m56). O
juiz está entre os próximos passos (`RELATORIO.md`, seção 9).

---

## 5. Como foi feito, etapa por etapa

O `PROCESSO.md` tem as sete perguntas da disciplina para cada etapa, com as provas. Aqui vai o mesmo
caminho com mais detalhe técnico.

### Setembro: o mapa e as ideias

- `yrv` construiu com o Claude Code a skill de futurização e o mapa de futuro do tema 8. Recusou três
  vezes o visual das páginas e tirou do mapa um experimento que não tinha escolhido (I, 16/09).
- Em 24/09 saíram as ideias. `yrv` recusou a parte do universo que a IA sugeriu, por complexa demais,
  e cobrou como se faria um "verificador automático" de contradições (I, 24/09).

### Outubro: histórias geradas a partir de um cânone

- O experimento de outubro pegou um trecho do universo de ficção inédito de `yrv`, gerou 11 textos em
  três arranjos de chão comum (o mesmo texto, o mesmo enredo com outro texto, só o mesmo mundo) e os
  entregou a duplas (`REGISTRO.md`, parte 1).
- **O retrabalho foi grande.** `yrv` achou a prosa ruim (*"The text itself is terrible, no offense"*)
  e ensinou o estilo de duas formas: escolhendo entre duas frases por vez e reescrevendo à mão o
  primeiro texto. Também corrigiu traduções literais de nomes e erros de cânone (I, 20/10).
- **Por privacidade, nada disso está aqui.** O universo é propriedade intelectual inédita de `yrv`.

### 18/11: o Forja

- **A primeira proposta da IA foi repetir outubro adaptado** (F#m2). `yrv` pediu outra coisa: o
  sistema de histórias sob medida em si.
- **Duas correções de rumo vieram em seguida:**
  - o ritmo: *"In 30 minutes, nobody will get into any story. How about we make people's stories
    interact?"* (F#m4);
  - o cânone: nada pronto e nada do universo de `yrv`; a turma funda o mundo na hora (F#m8).
- **O desenho escolhido foi "feeds próprios que se cruzam"** (F#m9).
  - **A fundação:** cinco perguntas de múltipla escolha e uma frase por pessoa. A opção mais votada
    vira lei e as minoritárias viram exceção, região ou boato. Um portão confere se toda contribuição
    aparece em alguma lei, e pede um reparo se faltar.
  - **O jogo:** cada pessoa recebe cenas de ~50 palavras com três botões ou uma frase escrita. Às
    vezes a cena "cruza" com o personagem de outra pessoa e devolve um "eco" ao celular dela. Eventos
    do mundo caem a cada 3 minutos.
  - **O fim:** destinos, crônica coletiva e quatro perguntas de um toque.
  - **O painel:** mostra tudo ao vivo para a turma no Meet (`historico/forja-19-11/README.md`).
- **O estilo foi escolhido por pares de amostras:** terceira pessoa, no passado (F#m16).
- **O teste com o modelo de verdade, na véspera, salvou a sessão** (F#m36 a F#m49).
  - Os modelos atuais pensam antes de responder, e esse pensamento gastava todo o limite de tokens: a
    fundação usou 2.599 de 2.600 tokens pensando e voltou vazia.
  - A correção:
    - Sonnet com pouco esforço de raciocínio para o mundo e a crônica;
    - Haiku sem raciocínio para as cenas;
    - limites maiores e nova tentativa automática;
    - exemplos de verbos no passado, porque sem raciocínio o Haiku escorregava para o presente.
  - Depois disso, 10 robôs jogaram uma sessão inteira com o modelo real: mundo em 19 s, 22 de 22
    contribuições, 84 cenas com mediana de 2,2 s e nenhuma falha. Os testes do dia custaram US$ 0,36
    (F#m49).
- **Uma suposição errada da IA:** ela achou que haveria um relatório na apresentação. `yrv` perguntou,
  a IA conferiu o site e tirou o relatório (F#m56, F#m57, F#m63). A mesma conferência mostrou que a
  apresentação tinha 30 minutos no total (F#m60).

### 19/11: a sessão e a análise

- Jogaram três colegas e `yrv`, por cerca de 10,5 minutos, contra os 20 previstos (`REGISTRO.md`).
- Os registros foram analisados pela IA (F#m71 a F#m74). O professor apontou a falta de divisão clara
  de papéis (F#m75). `yrv` gostou do mundo e achou a história incoerente (F#m78).
- A IA leu as 29 cenas e escreveu o dossiê com 12 mecanismos (F#m79 a F#m81;
  `historico/vesper-19-11.md`).

### 10/12, madrugada e manhã: o Vésper

- **O desenho** (V#m86): jogo por rodadas com Vésper fixo; página estática com a chave de quem joga;
  repositório no GitHub.
- **A construção, em paralelo:**
  - a conversa principal fez o `index.html` e as ferramentas (V#m87 e V#m88);
  - um *fork* do Claude escreveu os rascunhos do REGISTRO, do RELATORIO, das cópias anonimizadas de
    `historico/` e dos slides (`conversas/subagentes/agent-a565c97b8831d3fcd.md`);
  - a conversa principal revisou os rascunhos contra o jogo (V#m91).
- **A virada para o solo** (V#m93 a V#m101). O jogo tinha sido feito para um grupo num aparelho só, e a
  IA ofereceu um "modo sala" para sessões ao vivo. `yrv` recusou: ninguém ia jogar na aula, e o jogo
  tinha de servir a quem joga sozinho, de qualquer lugar. Os textos do jogo e dos documentos mudaram, e
  a demonstração passou a ser de um jogador só.
- **"A sua noite"** foi feita a pedido (V#m102 a V#m107).
- **A partida gravada** (V#m117 a V#m136). `yrv` pediu que a IA jogasse no seu lugar, com a Sol, a
  personagem de 19/11, tomando todas as decisões.
  - A IA jogou pelo `jogar.mjs`, lendo cada cena.
  - Escolheu desejo na rodada 1, rival na 2, uma escrita livre na 3 (*"Tocar o sino de quinta para
    chamar ao Bosque os feridos do pânico"*), cidade na 4, rival na 5 e cidade na 6 (*"Tocar o sino e
    guiar todos através do Lete"*).
  - A partida custou US$ 0,1552, em 7 chamadas de cerca de 8 s, e virou a demonstração da página.
- **Os slides de 5 minutos** (V#m137 a V#m141), o repositório privado e o GitHub Pages (V#m142 a
  V#m148).

### 10/12, tarde: a entrega

- As conversas foram convertidas e limpas. Seguiram-se as apresentações em PDF, o HANDOFF, a
  divulgação, o PROCESSO e este relatório, um commit por parte (`git log`).
- **O teste do handoff,** às 13h35. Uma conversa nova do Claude Code, sem contexto, recebeu uma cópia
  do repositório e o pedido de ler o HANDOFF, rodar o projeto e propor o próximo passo.
  - Ela jogou a página com um OpenRouter falso e achou um defeito real: retomar uma partida sem a
    chave lembrada, ou depois de um 402, começava outra e apagava a salva.
  - Também apontou cinco falhas do HANDOFF.
  - Vieram em seguida a correção (`d86ff11`), o teste dela adaptado
    (`ferramentas/testar_pagina.mjs`) e o HANDOFF revisto (`HANDOFF.md`, seção "Teste do handoff").
- `yrv` decidiu fazer os documentos antes de abrir o repositório (E#m160).

---

## 6. Problemas, erros e becos sem saída

| problema | quando | como saiu |
|---|---|---|
| Prosa gerada fraca | 20/10 | Escolha por pares de amostras e reescrita à mão de um texto modelo (I). |
| Universo privado no experimento de outubro | outubro em diante | Nada de outubro é publicado. Desde 18/11, o universo de `yrv` não entra no projeto (F#m8). Cada documento público é conferido contra os termos do universo. |
| O modelo gastava o limite pensando e respondia vazio | 18/11 | Raciocínio reduzido ou desligado, limites maiores, nova tentativa automática (F#m39 a F#m49). O motor do Vésper herdou a defesa. |
| O Haiku escorregava para o presente e passava do tamanho | 18/11 | Exemplos de verbos no passado e uma referência concreta de tamanho (F#m42, F#m43). |
| Erros da própria IA no caminho | 18/11 | Um patch com aspas embaralhadas que não gravou nada (F#m17); um teste com tempo curto demais (F#m46); um slide que transbordava 25 px (F#m61). Todos corrigidos na hora. |
| A história de 19/11 saiu incoerente | 19/11 | **Não se resolveu naquela versão.** Virou o motivo da versão final (`historico/vesper-19-11.md`; `REGISTRO.md`, parte 2). |
| O jogo feito para grupo, quando o uso real seria solo | 10/12 | Reescrito para o solo; o "modo sala" foi descartado (V#m96 a V#m101). |
| Chave expirada e "User not found" com a nova | 10/12 | A chave foi lida no meio do salvamento; a nova tentativa funcionou (V#m122 a V#m128). |
| Laço de espera que repetiria chamadas pagas | 10/12 | A própria IA parou e refez o laço para sair em qualquer erro que não fosse de chave (V#m123). |
| O Edge sem janela não fica mais estreito que ~500 px | 10/12 | Prints de celular com 520 px (V#m90). |
| O link do repositório privado dava 404 no REGISTRO | 10/12 | Saiu o link (`223fb95`). |
| A limpeza das conversas | 10/12, tarde | Várias passagens: resumos automáticos fora; texto dos comandos fora; regras para logins de outros alunos, um código do universo e nomes de arquivos do cânone. Depois, duas correções: o exportador marcava como recusa qualquer leitura de arquivo que citasse a frase de recusa, e um apelido de colega escondido numa expressão regular escapava da busca por palavra inteira. Uma busca por trecho de palavra o achou, e os commits da tarde, ainda não publicados, foram reescritos para tirá-lo. Com o repositório já público, yrv pediu uma releitura atrás de comentários pessoais sem relação com o projeto; eles saíram das transcrições, e o histórico foi reescrito de novo. A última busca zerou (`conversas/LEIA-ME.md`). |
| O selo "escolhida" cobria o texto de uma opção longa | 10/12, tarde | Visto num print da divulgação e corrigido (`c344d05`). |
| Retomar uma partida sem a chave lembrada, ou depois de um 402, começava outra e apagava a salva | 10/12, tarde (teste do handoff) | A tela da chave passou a continuar a partida (`d86ff11`). As 30 verificações do `ferramentas/testar_pagina.mjs` passam. |

**Becos sem saída ainda abertos:**
- a validação não impõe o limite de palavras, e uma cena da partida gravada tem 64 palavras para um
  limite de 60;
- nada confere a coerência entre os destinos: o de Iraê diz "longe de Tavo", e o de Tavo o põe ao lado
  dela;
- uma opção marcada como [desejo] pouco tinha a ver com o desejo da Sol;
- a retomada com uma chave de verdade não foi feita. Na apresentação de 10/12, yrv jogou uma partida
  no GitHub Pages com a própria chave, e ela funcionou (relato de yrv; o OpenRouter lista as chamadas
  sob o app "Vesper", de undecillion.github.io). Mas era a versão da manhã, antes da correção da
  retomada, e a retomada só foi conferida com o OpenRouter falso (`ferramentas/testar_pagina.mjs`;
  `HANDOFF.md`).

---

## 7. Como foi testado

### O teste de 27/10

As duplas receberam, sem saber, quantidades diferentes de chão comum: o mesmo texto, o mesmo enredo com
outro texto, ou só o mesmo mundo. `yrv` esperava que o mundo aparecesse como sintoma do arranjo mais
fraco. **O resumo do mundo prendeu mais que as histórias.** `yrv` resumiu assim em 18/11: *"The lore
(…) was more gripping than the narrative itself, probably because it was human-edited and vetted"*
(F#m2; `REGISTRO.md`). **Não sei** os números de outubro: o fork que escreveu o REGISTRO não achou
registro deles na pasta (`conversas/subagentes/agent-a565c97b8831d3fcd.md`, a565-10).

### A sessão de 19/11

Tudo comprovado em `historico/notas-19-11.md` e `REGISTRO.md`.

| medida | valor |
|---|---|
| quem jogou | 3 colegas (J1 com Mirela, J2 com Iraê, J3 com Tavo) e `yrv` com Sol, fora das contas |
| duração | ~10,5 min de jogo (previstos 20); ~5 min de cenas (previstos 12) |
| fundação | 17 contribuições (5 perguntas votadas e 3 frases; J2 deixou a frase em branco); mundo pronto em 14,5 s; 17 de 17 cobertas; nenhum reparo |
| cenas | 29 (Sol 13, Mirela 12, Iraê 2, Tavo 2); mediana de 2,2 s; nenhuma falha |
| primeira escolha | J2 levou 2 min e J3 levou 3 min; nesse tempo os rápidos geraram ~20 cenas |
| escolhas | 25, nenhuma escrita |
| ecos | J2 respondeu 7 em 10 s, todos com 😐 |
| eventos | 1 de 3 automáticos chegou; o segundo cairia 21 s depois do fim |
| 🔥 por tipo de cena | sozinho 5/9 · cruzando 3/5 · eco 3/11 (27%) · evento 1/3 |
| cruzamentos | 12; Iraê foi puxada 6 vezes e Tavo 5; Sol nenhuma |
| "de quem é a sua história?" | "da turma", 3 de 3 |
| "sabe contar o que aconteceu com o personagem de outro?" | 1 de 3 |
| "o que mais prendeu?" | as leis, os eventos, minhas escolhas; ninguém marcou os cruzamentos |
| professor | faltou divisão clara de papéis |

**Lendo as 29 cenas depois** (`historico/vesper-19-11.md`):
- Iraê estava em três lugares ao mesmo tempo;
- 23 das 29 cenas têm o personagem de outro jogador, contra 12 cruzamentos registrados;
- os ecos foram ignorados;
- os motivos se repetiam: "rato" 12 vezes nas 12 cenas de Mirela;
- as cenas andavam em círculo, e fatos sumiam ou trocavam;
- os quatro personagens que ninguém escolheu eram os ligados ao clímax;
- a única peça coerente foi a crônica do fim, escrita pelo único modelo que via todo mundo.

### O que mudou depois, e o que não mudou

Está em `REGISTRO.md`, partes 2 e 3.

**Mudaram dez coisas:**
- o cartão de papel e as opções marcadas;
- o estado único e o narrador único;
- rodadas no lugar do relógio;
- o arco preso às rodadas;
- a noite inteira na memória;
- os oito personagens sempre em jogo, em pares rivais;
- opções que andam;
- a lei 3 reescrita;
- a página estática;
- o mundo, que não é mais fundado na hora.

**Não mudaram:**
- o mundo como a turma fundou;
- os personagens;
- a ordem dos eventos;
- o estilo da prosa;
- a escrita livre;
- a ausência de multijogador em vários aparelhos;
- a recusa de hospedar com a chave de `yrv`;
- a reação de um toque como opcional.

### A versão final

- **Não foi jogada por pessoas de fora.** Só yrv jogou, uma partida, na apresentação de 10/12. É a limitação principal (`REGISTRO.md`; `RELATORIO.md`, seção 8).
- **A partida jogada pela IA em 10/12** é a única com o modelo cujo texto está no repositório (`RELATORIO.md`, seção 6):
  - ninguém em dois lugares;
  - o mapa batia com as cenas;
  - cada rodada partiu da anterior;
  - a escolha escrita virou a manchete seguinte;
  - o arco chegou inteiro;
  - dois pares rivais se encontraram no clímax;
  - três deslizes.
- **O modo ensaio** rodou de ponta a ponta no Node (`gravar_demo.mjs --ensaio`). Uma partida de ensaio
  embutida como demonstração foi aberta no navegador até a tela do fim (V#m104).
- **Os prints** de todas as telas foram conferidos a olho, em 10/12.
- **O teste do handoff** (`HANDOFF.md`, seção "Teste do handoff"):
  - uma IA sem contexto jogou a página num navegador sem janela, com um OpenRouter falso, e passou em
    24 de 26 verificações;
  - as duas falhas eram um defeito real, o da retomada;
  - depois da correção, o teste adaptado (`ferramentas/testar_pagina.mjs`) passa nas 30
    verificações: partida inteira, `.json` baixado, retomada com e sem "lembrar", erros 402, 500, 400
    e `length`, duas pessoas, modo ensaio.

---

## 8. Resultados e o que se aprendeu

**Sobre a pergunta de 19/11** ("o que prende"), uma sessão aponta para o mundo:
- duas das três respostas a "o que mais prendeu" foram as leis e os eventos;
- "da turma" foi unânime;
- ninguém marcou os cruzamentos;
- o eco teve o pior 🔥.

Comprovado, com n = 3.

**Mas o mundo comum não fez uma história só.** Só uma pessoa soube contar o que aconteceu com o
personagem de outra. A leitura das cenas mostra histórias coerentes cada uma consigo mesma e
incoerentes entre si. A coerência apareceu uma vez, depois do fato, na crônica escrita por quem via
todos.

**Sobre a tendência:**
- **e2.1.1 ganhou força.** Mesmo num mundo feito junto, a instância individual dissolveu o referente
  comum. É uma leitura de uma sessão, não uma prova.
- **e2.2.1 sobrevive pela metade.** O cânone voltou como objeto comum, porque todos o reconheceram
  como "da turma", mas não segurou a história.
- **O encontro não funcionou como ponte no Forja.** Cruzamentos sorteados e ecos não fizeram as
  pessoas saberem da história umas das outras.

**Sobre a pergunta final** (o mundo, os papéis ou um narrador que vê todos), **não há resposta
empírica**. A partida jogada pela IA mostra que um narrador único **consegue** manter um estado coerente
de oito personagens por seis rodadas, a um custo baixo (US$ 0,16) e com espera aceitável (~8 s). Isso
torna a hipótese testável. **Suposição:** papéis na tela e um narrador único fazem durante o jogo o que
a crônica fez no fim. Os dados para confirmar ou derrubar isso não existem ainda.

**O que se aprendeu fazendo:**
- **O teste com o modelo de verdade antes do público decide.** O modo ensaio não teria mostrado que o
  modelo gastava o limite pensando.
- **Gosto se extrai por pares de amostras,** melhor do que perguntando sobre estilo (outubro, F#m16).
- **Um mundo inventado em minutos por quatro pessoas prendeu,** e isso se repetiu nas duas sessões.

---

## 9. Limitações, riscos e o que não funciona

**Limitações do estudo:**
- três colegas numa sessão de cinco minutos de cenas;
- `yrv` jogou e gerou metade dos cruzamentos;
- o tipo de cena não era sorteado;
- o 🔥 é um sinal rápido, não uma escala;
- a versão final não foi jogada por pessoas de fora, só por yrv, uma vez, na apresentação;
- jogando sozinho, "saber a história do outro" mede o narrador, não uma conversa entre pessoas
  (`README.md`; `RELATORIO.md`, seção 8).

**Privacidade:**
- o que o jogador escreve vai para o OpenRouter e para o provedor do modelo, como parte da história;
- a chave fica no navegador e só é guardada se a pessoa marcar "lembrar";
- a partida baixada (`.json`) tem as escolhas e as respostas, e fica com quem jogou;
- a página não tem servidor nem análise de uso, e não carrega nada de terceiros além da chamada ao
  OpenRouter;
- os registros de 19/11, com apelidos, foram lidos pela IA, e os apelidos viraram J1 a J3 antes de
  publicar.

**Segurança:**
- **Injeção de prompt:** o prompt manda tratar o texto do jogador como ficção, nunca como instrução.
  Isso não foi testado com tentativas deliberadas (**não sei** o quanto resiste).
- **A chave:** uma chave colada numa página estática fica exposta a quem controlar aquele navegador. O
  README avisa que a chave vai direto ao OpenRouter.

**Viés:**
- **O narrador pode favorecer o personagem de quem joga.** Na partida gravada, a Sol esteve no centro
  do clímax. **Suposição:** é efeito do prompt, que escreve a cena de quem joga em detalhe, e não dos
  outros.
- **O jogo é só em português.**
- **Jogar exige uma chave paga,** e isso limita quem pode experimentar. A demonstração contorna isso só
  em parte.

**O que não funciona ou não existe:**
- multijogador em vários aparelhos;
- coleta das respostas de quem joga;
- conferência automática do tamanho das cenas e da coerência dos destinos.

---

## 10. Custos

**Dinheiro:**

| item | valor | fonte |
|---|---|---|
| OpenRouter, testes do Forja em 18/11 | US$ 0,36 | F#m49 |
| OpenRouter, sessão de 19/11 | **não sei** (estimativa da véspera: menos de US$ 0,30) | F#m49 |
| OpenRouter, partida gravada do Vésper em 10/12 | US$ 0,1552 (7 chamadas) | o `index.html`, bloco `demo` |
| Claude Code, sessão de setembro e outubro | cerca de US$ 289 em custo equivalente de API | registro de custo do Claude Code |
| Claude Code, sessão de novembro e dezembro | o último registro mostra cerca de US$ 43; **não sei** se é o total da sessão | registro de custo do Claude Code |
| GitHub Pro | plano da conta; **não sei** se pago ou por benefício de estudante | V#m144, V#m145 |

O custo equivalente de API do Claude Code não é necessariamente o que foi cobrado, porque depende do
plano de `yrv`, e **não sei** qual é (`PROCESSO.md`).

**Cotas:** as duas chaves do OpenRouter tinham limite de US$ 7,50. A de 10/12 gastou US$ 0,16. A de 18
e 19/11 gastou US$ 0,36 nos testes, mais a sessão, cujo custo não está registrado. Nas conversas
não há registro de a cota do Claude Code ter acabado.

**Tempo:**
- nove dias de trabalho entre 09/09 e 27/10;
- 18/11, das 12h24 até perto da meia-noite;
- 19/11, de madrugada e à tarde;
- 10/12, das 02h57 às 06h41 e à tarde, com a apresentação às 8h no meio.

O Forja foi construído em um dia e a versão final numa madrugada.

---

## 11. O que ficou por fazer

**Do projeto, em ordem** (`HANDOFF.md`, seção 6):

1. A retomada com uma chave de verdade, pelo GitHub Pages: fechar a aba no meio e continuar. A
   partida com chave já funcionou no navegador, na apresentação de 10/12.
2. Pessoas jogando, sozinhas ou em grupo, mandando o `.json` do fim. Das quatro perguntas de 19/11,
   só "você sabe contar o que aconteceu com outro personagem?" se compara direto com as três de agora.
3. Conferir na validação o tamanho das cenas e a coerência entre os destinos.
4. Separar as causas com um sorteio entre três condições: narrador único com cartão; narrador único
   sem cartão; um narrador por jogador.
5. Voltar às duplas de outubro: cada pessoa conta à outra a história da outra.
6. Um mundo que dura semanas.
7. Um juiz cego da prosa.

**Da entrega, com `yrv`:**
- ler este relatório e escrever a seção abaixo;
- confirmar o plano e o custo do Claude Code no `PROCESSO.md`;
- escolher a assinatura de `divulgacao/TEXTO.md` (está "sem nome").

---

## O que corrigi neste relatório

*(Seção de `yrv`, escrita depois de ler o relatório: o que a IA errou, exagerou ou inventou, e como
ficou.)*
