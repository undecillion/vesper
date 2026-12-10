# Forja — um mundo feito por todos, uma história para cada um

**CIN0055 — Tendências em Mídia e Interação · Tema 8: narrativa gerativa e coautoria · experimento final · `yrv`**

Um jogo de histórias ao vivo para uma turma inteira, em 30 minutos, pelo celular ou pelo navegador.
A turma funda um mundo com alguns toques. A máquina é obrigada a fazer caber **todas** as
contribuições num cânone só. Depois, cada pessoa vive uma história curta nesse mundo, e as histórias
se cruzam: uma cena sua pode puxar o personagem de outra pessoa, e o que aconteceu chega no celular
dela.

---

## A pergunta

> **Quando cada um recebe a sua história, num mundo que a turma acabou de inventar, o que prende:
> o que é meu, o que é dos outros, ou o mundo?**

No teste de outubro, com um mundo escrito e revisado por uma pessoa e histórias geradas a partir
dele, **o resumo do mundo prendeu mais que a história**. Uma leitura é que o que prende é a parte que
tem gente por trás. Este experimento muda a gente de lugar: o cânone passa a ser da turma, e as
histórias passam a carregar outras pessoas dentro.

Ele testa dois efeitos do meu mapa de tendências, um contra o outro:

- **e2.1.1** — com ficção sob medida, a conversa sobre a obra perde referente comum.
- **e2.2.1** — o objeto comum volta como especificação reproduzível (a semente, o cânone).

Se as cenas cruzadas prenderem mais que as cenas sozinho, e a maioria souber contar o que aconteceu
com o personagem de outra pessoa, o referente comum volta **pelo encontro**, não pela semente.
Se não, o e2.1.1 sobrevive: mesmo num mundo comum, a instância privada dissolve a conversa.

## A tecnologia emergente, e por que não dá com madura

1. **Cânone coletivo com portão de conformidade.** Cinco perguntas de múltipla escolha e uma frase
   livre por pessoa. A opção mais votada vira regra; as minoritárias entram como exceção, região,
   facção ou boato; cada frase escrita vira verdade do mundo. Um script confere se toda contribuição
   aparece em pelo menos uma lei, pede ao modelo um reparo do que faltou e, em último caso, inclui à
   força como boato. Nada da turma fica de fora, e o painel diz isso ("23 de 23 contribuições cabem no
   mundo").
2. **Narrativas individuais que se cruzam.** Cada cena é gerada para uma pessoa, condicionada ao
   cânone, ao histórico dela, à escolha que ela fez, aos eventos do mundo e, com certa frequência, ao
   estado de outro jogador. Quando há cruzamento, a cena devolve um **eco**: o que aconteceu com o
   outro personagem, que vai para o celular do outro jogador e entra na próxima cena dele.

Com tecnologia madura isso não existe. Mesa de RPG faz cânone coletivo e histórias cruzadas, mas
precisa de um mestre humano para vinte pessoas ao mesmo tempo. Twine e livro-jogo têm os ramos
escritos antes. MMO tem o mundo fixo, escrito pelo estúdio. Aqui o mundo não existia quatro minutos
antes.

## Como roda

```
python servidor.py --tunel        # sessão de verdade: servidor + link público
python servidor.py --ensaio       # sem modelo de linguagem, textos falsos, de graça
python servidor.py --testar       # uma chamada real de cânone + duas cenas, e sai
python simular.py --n 12 --chave <chave> --conduzir   # robôs jogando, para ensaiar
```

- Só biblioteca padrão do Python 3.10+. Nada para instalar.
- A geração usa o **OpenRouter**. A chave vai na variável `OPENROUTER_API_KEY` ou num arquivo
  `.chave_openrouter` nesta pasta (fora do git). Modelos padrão: `anthropic/claude-haiku-5.5` para as
  cenas e `anthropic/claude-sonnet-5.5` para o cânone e a crônica; troque com `FORJA_MODELO_CENA` e
  `FORJA_MODELO_CANONE`. O painel troca o modelo das cenas no meio da sessão sem perder nada.
- `--tunel` abre um link público temporário com o `cloudflared` (sem conta). Sem ele, o jogo fica em
  `http://localhost:8787`.
- O terminal imprime o endereço do **painel**, com uma chave. O painel é a tela que se compartilha no
  Meet: QR e nomes, votos ao vivo, o cânone com o nome de quem fez cada lei, o grafo de cruzamentos,
  o 🔥 por tipo de cena, a crônica e as respostas finais. Os botões de fase e de evento ficam nele.

## O fluxo (30 minutos)

| tempo | fase | o que a pessoa faz |
|---|---|---|
| 0–3 | entrada | digita um apelido |
| 3–7 | fundação | 5 toques e, se quiser, uma frase |
| ~7 | forja | espera ~30 s; vê o mundo e as leis em que ela está |
| 8–26 | histórias | escolhe um personagem (ou inventa um, em uma frase); lê cenas de ~50 palavras; reage com 🔥 😐 😴; toca uma de três opções ou escreve uma frase. A cada 4 min um evento atinge todo mundo |
| ~26 | destino | recebe o fim do seu personagem e responde 4 perguntas de um toque |
| ~29 | crônica | a máquina escreve a lenda da sessão; o painel mostra os resultados |

## O que é medido, por dentro da interação

Nada de questionário longo. Cada cena pede uma reação de um toque antes de mostrar as opções, e cada
cena sabe o seu tipo:

| tipo | o que é |
|---|---|
| **sozinho** | só a pessoa e o mundo |
| **cruzando alguém** | a cena puxou o personagem de outra pessoa |
| **mexeram comigo** | o eco que chegou porque outra pessoa cruzou com você |
| **evento do mundo** | a cena reagiu a um evento que atingiu todos |

Também se registra se a escolha foi por botão ou escrita, e o tempo de tudo. No fim, quatro toques:
o que mais prendeu, de quem é a sua história, se a pessoa reconheceu algo seu no mundo, e se sabe
contar o que aconteceu com o personagem de outra pessoa.

**O que isso não mede.** Não mede qualidade literária, e o 🔥 não é escala calibrada: é um sinal
rápido, comparável só dentro da mesma sessão. Com uma turma, os números são observação, não teste
estatístico. O tipo de cena não é sorteado de forma independente: os cruzamentos ficam mais comuns
depois que a pessoa passa duas cenas sozinha, e os eventos chegam em horas fixas. Isso entra na
leitura dos resultados.

## Estilo das cenas

Escolhido por pares de amostras: terceira pessoa, passado, ~50 palavras, um detalhe sensorial, e
opções com atitude. Ver `ESTILO.md`.

## Arquivos

| arquivo | o que é |
|---|---|
| `servidor.py` | servidor HTTP, estado da sessão, cruzamentos, eventos, log, túnel |
| `motor.py` | prompts, chamada ao OpenRouter, leitura do JSON, modo ensaio |
| `conteudo.py` | banco de perguntas da fundação (4 opções sorteadas de 6 a 8 por pergunta) e perguntas finais |
| `web/jogo.html` | a tela de quem joga |
| `web/painel.html` | a tela de quem conduz |
| `simular.py` | robôs que jogam, para ensaio |
| `ESTILO.md` | as regras de prosa das cenas e de onde vieram |
| `apresentacao/` | o deck de 5 minutos e o roteiro |
| `dados/` | o que cada sessão produz (fora do git) |

## Dados e privacidade

Cada sessão grava em `dados/` um log com cada voto, frase, cena, reação, escolha e evento, com hora,
e uma foto do estado salva a cada 30 segundos. A pessoa entra só com um apelido; não há conta, e-mail
nem rastreio. O que as pessoas escrevem vai para o modelo de linguagem, via OpenRouter, como material
da história. O prompt manda tratar isso como ficção e nunca como instrução, e transformar em algo
inofensivo o que for ofensivo.
