"""Textos fixos do experimento: o banco de perguntas da fundação e as perguntas finais.

Cada sessão sorteia 4 opções de cada pergunta a partir do banco, então duas turmas
nunca fundam o mesmo mundo com as mesmas peças.
"""
import random

# ---------------------------------------------------------------- fundação do mundo
# id curto -> usado nos códigos de contribuição (Q1A, Q1B... / F1, F2...)
BANCO = [
    {
        "id": "lugar",
        "titulo": "Onde fica este mundo?",
        "pool": [
            "Uma cidade-ilha que afunda devagar",
            "Um deserto de vidro",
            "Uma floresta que muda de lugar",
            "Uma estação no fundo do mar",
            "Um arquipélago de gelo",
            "Uma cidade debaixo da terra",
            "Um vale entre dois vulcões",
            "Um navio do tamanho de um país",
        ],
    },
    {
        "id": "raro",
        "titulo": "O que é raro e vale tudo?",
        "pool": [
            "Água doce",
            "Silêncio",
            "Nomes verdadeiros",
            "Memórias",
            "Sementes",
            "Luz do sol",
            "Sono sem sonhos",
            "Promessas cumpridas",
        ],
    },
    {
        "id": "poder",
        "titulo": "Quem manda?",
        "pool": [
            "Uma rainha que ninguém viu",
            "Um algoritmo muito antigo",
            "Os mortos",
            "Ninguém, e esse é o problema",
            "As crianças",
            "Uma guilda de cartógrafos",
            "Um oráculo que mente",
            "Quem tiver o maior barco",
        ],
    },
    {
        "id": "proibido",
        "titulo": "O que é proibido?",
        "pool": [
            "Olhar o céu à noite",
            "Mentir",
            "Esquecer alguém",
            "Atravessar o rio",
            "Cantar",
            "Ter um nome só",
            "Escrever",
            "Sair depois do sino",
        ],
    },
    {
        "id": "tom",
        "titulo": "Que tipo de história?",
        "pool": [
            "Épica",
            "Sombria",
            "Absurda",
            "Melancólica",
            "Cômica",
            "De mistério",
        ],
    },
]

FRASE_TITULO = "Uma verdade deste mundo"
FRASE_DICA = "Uma frase. Ex.: Os gatos sabem quando alguém vai mentir."
FRASE_MAX = 110

LETRAS = "ABCD"


def sortear_perguntas(semente=None):
    """Devolve as 5 perguntas da sessão, cada uma com 4 opções sorteadas e códigos fixos."""
    rng = random.Random(semente)
    perguntas = []
    for n, p in enumerate(BANCO, start=1):
        opcoes = rng.sample(p["pool"], 4)
        perguntas.append({
            "id": p["id"],
            "n": n,
            "titulo": p["titulo"],
            "opcoes": [
                {"id": f"Q{n}{LETRAS[i]}", "texto": t} for i, t in enumerate(opcoes)
            ],
        })
    return perguntas


# ---------------------------------------------------------------- reações e final
REACOES = {"fogo": "🔥", "ok": "😐", "sono": "😴"}

FINAIS = [
    {
        "id": "prendeu",
        "titulo": "O que mais te prendeu?",
        "opcoes": [
            {"id": "minhas", "texto": "As minhas escolhas"},
            {"id": "cruzamentos", "texto": "Cruzar com outras pessoas"},
            {"id": "eventos", "texto": "Os eventos do mundo"},
            {"id": "leis", "texto": "As leis que a turma criou"},
        ],
    },
    {
        "id": "dono",
        "titulo": "De quem é a sua história?",
        "opcoes": [
            {"id": "minha", "texto": "Minha"},
            {"id": "maquina", "texto": "Da máquina"},
            {"id": "turma", "texto": "Da turma"},
            {"id": "ninguem", "texto": "De ninguém"},
        ],
    },
    {
        "id": "reconheceu",
        "titulo": "Você reconheceu algo seu no mundo?",
        "opcoes": [
            {"id": "pesou", "texto": "Sim, e pesou na história"},
            {"id": "nao_pesou", "texto": "Sim, mas não fez diferença"},
            {"id": "nao", "texto": "Não reconheci"},
        ],
    },
    {
        "id": "outro",
        "titulo": "Você sabe contar o que aconteceu com o personagem de outra pessoa?",
        "opcoes": [
            {"id": "varios", "texto": "Sim, de mais de um"},
            {"id": "um", "texto": "Sim, de um"},
            {"id": "nenhum", "texto": "Não"},
        ],
    },
]
