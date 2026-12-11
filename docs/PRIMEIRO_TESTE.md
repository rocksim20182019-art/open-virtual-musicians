# Primeiro teste MIDI

Gerar uma demonstração:

```sh
python3 -m drummer --output bateria_demo.mid --bars 4 --bpm 92
python3 -m unittest discover -s tests -v
```

Importe `bateria_demo.mid` em uma pista de instrumento virtual de bateria no Logic Pro ou Addictive Drums 2. O motor usa canal MIDI 10 e notas compatíveis com General MIDI (o mapeamento do instrumento pode precisar de adaptação).

Este é um **protótipo de escrita e execução MIDI**, ainda não possui escuta, análise de áudio, conversa ou aprendizado. Esses módulos serão desenvolvidos posteriormente.
