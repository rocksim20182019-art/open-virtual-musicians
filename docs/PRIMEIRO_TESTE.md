# Como testar o baterista

## Teste inicial sem gravação
```sh
python3 -m drummer --output bateria_demo.mid --bars 4 --bpm 92
```

## Teste com uma base real
Converta a guitarra ou o baixo para WAV **PCM 16-bit, mono ou estéreo, sem compressão**.
Recomenda-se um trecho de 8 a 30 segundos, com pulsação clara e andamento estável.

```sh
python3 -m drummer --wav caminho/para/minha_base.wav --output acompanhamento.mid
```

Importe o WAV e o MIDI no Logic Pro e confira se o primeiro ataque e o BPM foram identificados corretamente. Utilize Addictive Drums 2 ou outro instrumento de bateria compatível com o mapeamento General MIDI.

## Validação
```sh
python3 -m unittest discover -s tests -v
```

## O que ainda não faz
- Não reconhece acordes, estilos, instrumentos ou forma musical.
- Não identifica compassos compostos ou mudanças de andamento.
- Pode estimar 2x ou 1/2 do BPM em gravações complexas.
- O acompanhamento usa um padrão 4/4 simples; ainda não adapta as notas aos ataques individuais da música.
- É um protótipo de análise e sincronização, não um baterista musicalmente autônomo.
