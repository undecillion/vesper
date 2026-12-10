# Estilo das cenas

Escolhido por pares, em 18/11/2026: duas versões da mesma cena, uma dimensão variando por vez.
As regras abaixo estão no prompt (`ESTILO_CENA` em `motor.py`).

| dimensão | escolhido | descartado |
|---|---|---|
| voz | **terceira pessoa, passado**, pelo nome do personagem | segunda pessoa, presente ("você") |
| densidade | **meio-termo, 45 a 55 palavras**: frases completas, **um** detalhe sensorial | seco (~35, telegráfico) e cheio (~65, com atmosfera) |
| botões | **com tempero**: cada opção carrega atitude ou uma pequena virada | neutros (verbo + objeto) |

**A amostra que serviu de régua** (versão em terceira pessoa):

> A maré subiu mais um degrau naquela noite. Ilsa esperava no cais com o último odre de água doce
> amarrado nas costas. Um gato sentou-se diante dela e não piscou — ali, isso queria dizer que alguém
> por perto ia mentir. Atrás dela, uma voz perguntou, gentil demais: — Precisa de ajuda com esse peso?
>
> [ Entregar o odre e torcer ] [ Mentir de volta, melhor ] [ Seguir o gato ]

**Consequências no resto do sistema.** O eco (o card que chega quando outra pessoa cruza com o seu
personagem) e o destino final também saem em terceira pessoa. A interface continua falando com o
jogador por "você" ("→ você: Seguir o gato", "mexeu com você"): a moldura é do jogador, a prosa é do
personagem.
