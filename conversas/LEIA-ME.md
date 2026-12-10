# Conversas com IA

O projeto inteiro foi feito em conversa com o **Claude Code**, o agente de programação da
Anthropic que roda no terminal, em duas sessões longas: uma de setembro e outubro, outra de
novembro e dezembro. Pelo que está registrado, nenhuma outra IA de conversa entrou no movimento 3.
Além disso, o próprio jogo chama um modelo de linguagem pelo OpenRouter (ver "O que não está aqui").

| arquivo | o que tem | quando |
|---|---|---|
| [`2026-09-09_a_10-27-indice.md`](2026-09-09_a_10-27-indice.md) | **só o índice** da sessão de setembro e outubro: o mapa de futuro (movimento 2), as ideias e o experimento de outubro. A transcrição não é publicada; o motivo está no próprio arquivo. | 09/09 a 27/10 |
| [`2026-11-18_19-forja.md`](2026-11-18_19-forja.md) | o **Forja**: a ideia, a construção, o teste com o modelo de verdade, os slides de 19/11, a sessão com a turma e a leitura do que deu errado | 18 e 19/11 |
| [`2026-11-28_12-10-vesper.md`](2026-11-28_12-10-vesper.md) | o **Vésper**: a versão final, a correção para "jogo solo e público", a partida gravada (jogada pelo Claude no meu lugar, como Sol), os slides de 10/12, o repositório e o GitHub Pages | 28/11 e 10/12 |
| [`2026-12-10-entrega-final.md`](2026-12-10-entrega-final.md) | esta entrega: as conversas, o `PROCESSO.md`, o relatório completo, o handoff, a divulgação, o teste do handoff e a correção que ele pediu | 10/12 |
| [`subagentes/`](subagentes/) | quatro conversas que o Claude Code abriu: duas leituras do site da disciplina (19/11 e 10/12); um *fork*, uma cópia dele que escreveu em paralelo os primeiros rascunhos do REGISTRO, do relatório e dos slides (10/12); e o **teste do handoff**, uma conversa nova, sem contexto, que leu o `HANDOFF.md` numa cópia do repositório e rodou o projeto ([`agent-a6c6a3effa195533a.md`](subagentes/agent-a6c6a3effa195533a.md), 10/12) | 19/11 e 10/12 |

## Como as transcrições foram feitas

- **Fonte:** os arquivos `.jsonl` que o Claude Code grava em `~/.claude/projects/`, um por sessão
  e um por subagente. Um script converteu cada um para Markdown. O script não está aqui porque a
  lista do que ele mascara é, ela mesma, o que não pode sair.
- **O que ficou:**
  - as minhas mensagens e as respostas em texto do Claude, menos os comentários pessoais (ver
    "O que saiu");
  - uma linha por ferramenta que ele usou, com a descrição que ele mesmo deu ("Download the course
    page…") e, para arquivos, o caminho;
  - as perguntas de múltipla escolha que ele me fez, com as opções e a minha resposta;
  - as ações que eu interrompi ou recusei, marcadas com ✋, e as que as permissões do próprio Claude
    Code bloquearam, marcadas com ⛔;
  - nos subagentes, o relatório final que cada um devolveu.
- **O que saiu:**
  - a saída das ferramentas: o conteúdo dos arquivos lidos e o resultado dos comandos;
  - o texto dos comandos;
  - o raciocínio interno do modelo;
  - as mensagens automáticas do sistema;
  - os resumos que o Claude Code escreve quando o contexto enche (fica só uma linha marcando o ponto);
  - comentários pessoais, meus e do Claude, sem relação com a construção do projeto, e as linhas de
    ferramenta sobre eles;
  - as mensagens de outras pessoas num grupo da turma, coladas numa mensagem minha: de cada uma
    ficou só um resumo, entre colchetes. A resposta do assistente da disciplina ficou inteira.
- **O que foi mascarado:**

  | marca | no lugar de |
  |---|---|
  | `[yrv]` | o meu nome |
  | `J1`, `J2`, `J3` | os três colegas que jogaram em 19/11, os mesmos do `REGISTRO.md` |
  | `[outro aluno]`, `[entrada de outro aluno removida]` | logins e repositórios de outros alunos, que apareceram em textos colados do site |
  | `[universo autoral]`, `[mundo de outubro]`, `[personagem do cânone]`, `[pasta do cânone]` e parecidos | o meu universo de ficção inédito e o mundo do experimento de outubro (ver o índice de setembro e outubro) |
  | `[raiz]`, `[temp]` | caminhos de pastas no meu computador; `[raiz]` é a pasta do projeto |
  | `[histórico do Claude Code]`, `[memória do Claude Code]` | a pasta onde o Claude Code guarda as sessões, e as notas de memória que ele leva de uma sessão para outra |
  | `[nomes removidos]` | as listas de quem apresentava em cada data, copiadas do calendário da disciplina |
  | `[link do Drive removido]`, `[link do Meet removido]` | links privados |

- **Âncoras:** cada mensagem tem um número (`m1`, `m2`, …) e uma âncora, para o `PROCESSO.md`
  apontar o trecho, por exemplo [`2026-11-18_19-forja.md#m8`](2026-11-18_19-forja.md#m8).
- **Idioma e hora:** as conversas foram em inglês, com os textos do jogo em português; o pedido e o
  relatório final do teste do handoff foram em português. Os horários são de Brasília (UTC−3).
- **Conferência:** depois da conversão, uma busca automática procurou nos arquivos e-mails,
  telefones, chaves de API, nomes dos colegas, links privados e os termos do universo autoral,
  inclusive palavras do material privado de outubro que não aparecem no material público. O que
  apareceu foi mascarado, e a busca foi repetida até não sobrar nada. A última passagem procurou
  também por trecho de palavra e achou um apelido escondido numa expressão regular. Os commits que
  o continham ainda não tinham sido publicados e foram reescritos antes de o repositório abrir.
  Com o repositório já aberto, reli as conversas inteiras atrás de comentários pessoais sem relação
  com o projeto. Os que apareceram saíram, e os commits já publicados foram reescritos de novo,
  para que também não ficassem no histórico.

## O que não está aqui

- **O que o modelo do jogo escreveu.** Em 19/11, o Forja gerou o mundo, 29 cenas, os destinos e
  a crônica: está tudo em [`../historico/vesper-19-11.md`](../historico/vesper-19-11.md). A partida
  gravada do Vésper, de 10/12, está dentro do [`../index.html`](../index.html), no bloco `demo`.
- **O fim desta sessão.** A transcrição de 10/12 foi exportada durante a própria entrega, então
  as últimas mensagens dela podem faltar. O que veio depois está no histórico de
  commits.
