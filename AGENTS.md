# AGENTS.md

Antes de qualquer coisa, leia o [`HANDOFF.md`](HANDOFF.md): o que é o projeto, como rodar, o estado atual,
os próximos passos e as decisões que não se deve desfazer.

Quatro regras que valem sempre:
- nada do universo de ficção do autor entra neste repositório (ver HANDOFF, premissa 1);
- nenhuma chave de API em arquivo nenhum; a chave do OpenRouter vem da tela do jogo ou da variável `OPENROUTER_API_KEY`;
- o bloco `<script id="motor">` do `index.html` não pode tocar no DOM, porque as ferramentas de Node o carregam;
- textos do jogo e documentos em português do Brasil.
