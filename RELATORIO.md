# Vésper — relatório do projeto-experimento

**CIN0055 — Tendências em Mídia e Interação · Tema 8: narrativa gerativa e coautoria · `yrv` ·
dezembro de 2026**

## Resumo

- **O que testei:** o que acontece com a conversa sobre uma obra quando cada pessoa recebe a sua
  própria versão gerada por IA.
- **Em três versões:**
  - em outubro, duplas lendo histórias diferentes do mesmo mundo;
  - em 19/11, um jogo ao vivo em que a turma fundou um mundo, Vésper, e cada um jogou a sua
    história nele;
  - a versão final, um jogo por rodadas em Vésper com um narrador só.
- **O que se viu em 19/11:** o mundo prendeu, mas as histórias saíram desconexas. Só 1 de 3
  colegas soube contar o que aconteceu com o personagem de outro. A única peça coerente foi a
  crônica final, escrita pelo único modelo que via todo mundo.
- **A versão final** aposta em papéis claros e num narrador que vê todos. Ela não foi testada com
  a turma.

---

## 1. Tema e pergunta

O meu mapa de tendências (tema 8) parte de uma suposição: ficção sob medida está ficando trivial.
Dois efeitos desse mapa brigam entre si:

- **e2.1.1:** com ficção sob medida, a conversa sobre a obra perde o referente comum. Se cada um
  leu uma coisa, não há o que comentar junto.
- **e2.2.1:** o objeto comum volta como especificação reproduzível: a semente, o cânone, o mundo.

O experimento perguntou, em cada etapa, quanto de chão comum basta para que histórias individuais
ainda sejam assunto de todos. A pergunta mudou duas vezes:

| quando | a pergunta |
|---|---|
| out. | Quanto de chão comum uma história gerada precisa para que duas pessoas com versões diferentes consigam conversar sobre ela: o texto, a estrutura ou só o mundo? |
| 19/11 | Quando cada um recebe a sua história, num mundo que a turma acabou de inventar, o que prende: o que é meu, o que é dos outros ou o mundo? |
| final | **Quando cada pessoa vive a sua história num mundo comum, o que faz essas histórias virarem uma só: o mundo, os papéis ou um narrador que vê todo mundo?** |

## 2. As três versões

| | outubro (teste, 27/10) | Forja (apresentação, 19/11) | Vésper (versão final) |
|---|---|---|---|
| **o mundo** | um cânone escrito e revisado por mim | fundado na hora pela turma: 5 votos e uma frase por pessoa | Vésper, o mundo fundado em 19/11, fixo |
| **a história** | ~850 palavras, gerada antes, lida sozinho | cenas de ~50 palavras geradas na hora, uma por pessoa | rodadas escritas para todos de uma vez |
| **o encontro** | duplas conversando depois de ler | cruzamentos sorteados e ecos no celular do outro | quem está no mesmo lugar se encontra, dos dois lados |
| **o tempo** | 15 min | relógio, eventos a cada 3 min | 6 rodadas, arco fixo |
| **como abre** | um HTML, sem rede | servidor no meu computador + link temporário | um HTML; chave do OpenRouter de quem visita, ou demonstração |
| **o que ensinou** | o resumo do mundo prendeu mais que as histórias | o mundo prende, mas mundo comum e cruzamentos não fazem uma história | ainda não foi jogada com a turma |

**Por que precisa de tecnologia emergente.** Uma mesa de RPG faz um mundo comum com histórias
que se cruzam, mas precisa de um mestre humano. Um livro-jogo e o Twine têm os ramos escritos
antes, e um MMO tem o mundo fixo do estúdio. Aqui um modelo de linguagem faz três coisas que
nenhuma dessas ferramentas faz:
- escreve, em segundos, a rodada de até oito pessoas ao mesmo tempo;
- respeita as leis de um mundo que a turma inventou;
- aceita escolhas escritas livremente.

## 3. Método: o que foi medido em 19/11

Nada de questionário longo. As medidas estavam dentro do jogo:

- **Reação de um toque por cena (🔥 😐 😴).** Cada cena sabia o seu tipo:
  - sozinho;
  - cruzando alguém;
  - eco (outra pessoa mexeu com você);
  - evento do mundo.
- **As escolhas:** botão ou frase escrita, com a hora de tudo.
- **Quatro perguntas de um toque no fim:**
  - o que mais prendeu;
  - de quem é a sua história;
  - se a pessoa reconheceu algo seu no mundo;
  - se sabe contar o que aconteceu com o personagem de outra pessoa.
- **O log completo da sessão:** cada voto, cena, reação, escolha e evento. A partir dele, li as 29
  cenas uma a uma depois da aula (`historico/vesper-19-11.md`).

## 4. Resultados de 19/11

| medida | valor |
|---|---|
| colegas que jogaram | 3 (mais eu, que saio das contas) |
| duração | ~10,5 min de jogo (previsto: 20); ~5 min de cenas (previsto: 12) |
| fundação | 17 contribuições, mundo pronto em 14,5 s, 17/17 cobertas, 0 reparos |
| cenas | 29 (Sol 13, Mirela 12, Iraê 2, Tavo 2); mediana de 2,2 s por cena; nenhuma falha |
| tempo até a 1ª escolha | 2 min (J2) e 3 min (J3) |
| escolhas | 25, nenhuma escrita |
| cruzamentos | 12; Iraê foi puxada 6 vezes e Tavo 5; Sol nenhuma |
| 🔥 por tipo de cena | sozinho 5/9 · cruzando 3/5 · eco 3/11 (27%) · evento 1/3 |
| eventos | 1 de 3 automáticos (os grilos calam); o clímax só disparava por botão |
| de quem é a sua história | "da turma", 3/3 |
| sabe contar a história de outro | 1/3 |
| o que mais prendeu | as leis · os eventos · minhas escolhas; ninguém marcou "cruzar com outras pessoas" |

O professor observou que faltou uma divisão clara de papéis: não dava para entender o que estava
acontecendo, por quê, nem quem tinha que fazer o quê.

## 5. A história de Vésper, e por que ficou incoerente

**O mundo.** *"Sob a terra, uma cidade planta esperança e obedece a quem mente."*
- Vésper é uma cidade em cavernas iluminadas por fungos e lampiões de cultivo.
- Semente é dinheiro, e só germina sob a luz do Bosque, que também cura.
- Governa um Oráculo que sempre mente.
- É proibido atravessar o rio Lete. Do outro lado, dizem, o Oráculo não consegue mentir.
- Os animais anunciam o que vem.
- A máquina gerou oito personagens com desejos que se chocam, e quatro eventos que formam um arco:
  1. os grilos calam;
  2. o Oráculo diz a verdade por um dia;
  3. os lampiões falham;
  4. o Lete sobe.

**O que aconteceu.** Houve uma situação: sementes contrabandeadas, um guarda e a noite em que os
grilos calaram. Não houve enredo:
- nenhuma das 25 escolhas mudou a história de outra pessoa;
- Sol passou nove cenas diante do mesmo guarda, que nem a prendeu nem foi embora;
- Mirela passou sete sendo interrogada na mesma grade.

A causalidade só apareceu na crônica final: *"o silêncio dos grilos entregou o que as vozes
tentaram ocultar"*.

**Por quê.** A análise completa lista 12 mecanismos. Eles se resumem em cinco causas:

1. **Cada cena era gerada isolada, sem um estado comum do mundo.**
   - O cruzamento punha o personagem do outro na minha cena a partir do último resumo dele, mas a
     história dele não andava.
   - Iraê estava no Mercado, nas raízes do Bosque e numa grade perto do Lete ao mesmo tempo.
   - 23 das 29 cenas têm o personagem de outro jogador, contra 12 cruzamentos registrados.
2. **O ritmo de cada jogador decidia quem era protagonista.**
   - O par de cada cruzamento era quem tinha menos cruzamentos, e puxar também contava. Os rápidos
     nunca eram puxados.
   - Os lentos ficavam congelados no último resumo e eram copiados nas cenas dos outros.
   - Os ecos que recebiam não entravam nas cenas deles.
3. **A memória era curta e os resumos contaminavam.**
   - Cada cena via só os últimos quatro resumos, e o desejo do personagem não entrava neles.
   - O Oráculo e uma semente entregue sumiram.
   - Um resumo chamou Iraê de "a sacerdotisa", e as cenas seguintes herdaram o erro.
4. **Os papéis e o arco estavam no cânone, mas não na tela nem nas cenas.**
   - Os desejos foram decorativos, menos no par Iraê/Tavo.
   - Os quatro personagens que ninguém escolheu eram justamente os ligados ao clímax.
   - O relógio disparava só três eventos, e o jogo fechou 21 s antes da virada.
   - É o que o professor apontou.
5. **As opções andavam em círculo.** Mentir, confessar, cantar mais alto, sempre diante da mesma
   pessoa. Havia tensão sem avanço.

Também houve erros menores: uma fala atribuída ao personagem errado, grilos que voltam a cantar depois do
evento que os calou, e o portão de cobertura conferindo o código do voto, não o conteúdo da lei.

## 6. O que mudou na versão final

O Vésper é uma página HTML estática, sem servidor. Quem visita cola a própria chave do
OpenRouter, que fica no navegador. Sem chave, uma demonstração repassa uma partida gravada. Cada
mudança responde a uma das causas acima (o vínculo um a um está em `REGISTRO.md`).

- **O mundo é Vésper, fixo, com cada lei mostrando os votos ou a frase de onde veio.** A lei 3
  agora diz que mentir é crime para todos, menos para o Oráculo, o que repõe o voto que o portão
  deixou passar.
- **Oito personagens em quatro pares rivais, cada par começando no mesmo lugar.**
  - Iraê × Tavo, no Mercado.
  - Mirela × Ozias, na Câmara do Oráculo.
  - Bento × Caio, na Margem do Lete.
  - Sol × Dona Nara, no Bosque.
  - Todos estão sempre em jogo: quem ninguém escolhe é jogado pelo narrador, seguindo o desejo.
  - De uma a oito pessoas jogam num aparelho só.
- **Um cartão de papel por jogador:** quem você é, o que quer, quem está no caminho, o seu trunfo,
  onde está e quem está com você. As três opções vêm marcadas: **[desejo]**, **[rival]**,
  **[cidade]**. A escrita livre continua.
- **Rodadas no lugar do relógio.** São seis rodadas, e cada uma só é escrita quando todos
  escolheram. Uma única chamada ao modelo (Sonnet 5.5) escreve a rodada de todos a partir de um
  estado único: onde cada um está, os fatos até ali e a noite inteira. Quem está no mesmo lugar se
  encontra, e o encontro é o mesmo para os dois.
- **O arco preso às rodadas.**
  - Rodada 1: os grilos calam.
  - Rodada 3: o Oráculo diz a verdade.
  - Rodada 5: os lampiões falham.
  - Rodada 6: o Lete sobe, e cada personagem escolhe entre atravessar ou afundar.
  - Depois vêm os destinos de todos, a crônica, três perguntas de um toque e o download da partida
    em `.json`.
- **Um mapa da noite** com os quatro lugares e quem está em cada um.
- **"A sua noite"**, no fim: quem cruzou o seu caminho, quantas rodadas com o rival, o que cada
  escolha perseguiu e quanto tempo levou para decidir. Fica depois das três perguntas, para não
  soprar a resposta de "você sabe contar o que aconteceu com outro personagem?".

### A primeira partida com o modelo (10/12)

A demonstração do `index.html` é uma partida de verdade com o Sonnet 5.5: uma jogadora, Sol, e os
outros sete com o narrador. As escolhas foram feitas uma a uma, lendo cada cena, com uma escrita
livre na rodada 3. Não é um teste com pessoas, mas mostra se o narrador único faz o que prometo:

- **Ninguém esteve em dois lugares**, e o que cada personagem do narrador fazia no mapa batia com o
  que aparecia na cena da Sol (Dona Nara a encontra escondida nas duas versões da rodada 2).
- **Cada rodada partiu da escolha anterior.** A escolha escrita ("tocar o sino de quinta para chamar
  ao Bosque os feridos do pânico") virou a manchete da rodada 4.
- **O arco chegou inteiro**, e no clímax dois pares rivais se encontraram no mesmo lugar (Sol e Dona
  Nara, Iraê e Tavo). A crônica reconta a noite na ordem certa.
- **Custo e espera:** 7 chamadas, US$ 0,16, uns 8 segundos por rodada.
- **O que ainda escapa:** uma cena passou do limite de 60 palavras (64); uma opção marcada como
  "seu desejo" pouco tinha a ver com o desejo da Sol; e um destino diz que Iraê plantou "longe de
  Tavo" enquanto o de Tavo o põe ao lado dela.

## 7. A resposta, parcial

**Sobre a pergunta de 19/11** (o que prende), os dados de uma sessão apontam para o mundo:
- duas das três respostas a "o que mais prendeu" foram as leis e os eventos;
- "da turma" foi a resposta de todos a "de quem é a sua história";
- ninguém escolheu os cruzamentos;
- o eco teve o pior 🔥 (27%).

**Mas o mundo comum não bastou para fazer uma história só.**
- Só uma pessoa disse que sabe contar o que aconteceu com o personagem de outra.
- Lendo as cenas, a história não existia: cada cena era coerente consigo mesma e com o cânone, e
  incoerente com as outras.

Isso conta a favor do e2.1.1: mesmo num mundo feito junto, a instância individual dissolve o
referente comum. O e2.2.1 sobrevive pela metade: o cânone voltou como objeto comum, porque todos
o reconheceram como "da turma", mas não segurou a história.

**Sobre a pergunta nova**, a resposta de 19/11 é que o mundo sozinho não faz as histórias virarem
uma. A coerência apareceu uma vez, depois do fato, no único texto escrito por quem via todos. A
versão final testa se papéis claros e um narrador que vê todos, durante o jogo, fazem o que a
crônica fez no fim. É uma hipótese construída a partir das observações, não um resultado.

## 8. Limitações

- **Poucas pessoas.** Foram três colegas numa sessão de cinco minutos de cenas. Os números são
  observação, não estatística.
- **Eu joguei,** e Sol gerou metade dos cruzamentos. Saí das contas de 🔥, mas não do que aconteceu
  na história.
- **O tipo de cena não era sorteado.** Os cruzamentos ficavam mais prováveis depois de duas cenas
  sozinho, e os eventos tinham hora marcada.
- **O 🔥 é um sinal rápido**, não uma escala calibrada.
- **A versão final não foi jogada pela turma.** O encerramento foi uma apresentação de cinco
  minutos sobre as mudanças, sem sessão de jogo; a versão final fica num link público, para quem
  quiser jogar sozinho. As mudanças se justificam pelas observações de 19/11; nenhuma foi validada.
- **Num aparelho só,** passado de mão em mão, as pessoas podem ver as cenas umas das outras. Isso muda
  o que "saber a história do outro" quer dizer em relação a 19/11.

## 9. O que eu faria com mais um semestre

1. **Jogar a versão final com grupos** e repetir as quatro perguntas, comparando com 19/11.
2. **Separar as causas.** Um sorteio entre três condições:
   - narrador único com cartão de papel;
   - narrador único sem cartão;
   - um narrador por jogador, como no Forja.

   Isso diz o que fez a diferença: os papéis ou quem narra.
3. **Voltar às duplas de outubro.** Depois de jogar, cada um conta ao outro a história do outro,
   e a conversa é observada. É o teste direto do referente comum.
4. **Um mundo que dura semanas**, com sessões que herdam os fatos das anteriores. O referente
  comum se acumula ou se dissolve?
5. **Um juiz cego da prosa**, para saber se uma reação veio do encontro ou de uma cena mais bem
  escrita.

---

**Arquivos:**
- `REGISTRO.md`: o que a turma fez, o que mudei e o que não mudei, com o vínculo entre cada
  observação e cada mudança.
- `historico/notas-19-11.md`: os números da sessão.
- `historico/vesper-19-11.md`: o mundo completo, a análise dos 12 mecanismos e as 29 cenas na
  íntegra, com os destinos e a crônica.
