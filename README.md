# Open Virtual Musicians

Projeto de músicos virtuais conversacionais, com prioridade para o baterista.

Idealização e direção artística: José Barros. Desenvolvimento com assistência do ChatGPT.

Objetivo de longo prazo: analisar bases musicais e gerar acompanhamento MIDI expressivo utilizando instrumentos virtuais existentes.

## Protótipo atual

Já existe um motor inicial que cria MIDI de bateria em 4/4, sem bibliotecas Python adicionais. **Ainda não analisa áudio nem conversa com o produtor.**

```sh
python3 -m drummer --output bateria_demo.mid --bars 4 --bpm 92
python3 -m unittest discover -s tests -v
```

Veja `docs/PRIMEIRO_TESTE.md` para testar no Logic Pro ou Addictive Drums 2.
