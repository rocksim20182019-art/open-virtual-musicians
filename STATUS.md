# Estado do projeto — 11/12/2026

## Concluído
- Desktop Commander online no iMac Monterey; GitHub sincronizado por SSH.
- Motor de bateria MIDI em 4/4, com humanização leve.
- Primeiro analisador WAV PCM 16-bit (mono/estéreo) e estimativa de ataques/tempo.
- Geração de MIDI com andamento estimado e deslocamento do início.
- Sete testes automáticos aprovados, incluindo áudio sintético de 100 BPM.

- Controle inicial de swing no chimbal no modo MIDI manual.

## Limitações
- Estimativa de andamento não validada em música real.
- Não existe ainda escuta semântica, percepção de harmonia, estrutura ou aprendizado.
- Acompanhamento usa padrão genérico 4/4 sincronizado; não reage individualmente aos instrumentos.
- Mac mini doméstico ainda não está configurado para acessar o repositório.

## Próximos passos
1. Testar WAV real de guitarra/baixo e verificar BPM, alinhamento e erros.
2. Melhorar algoritmo e criar interpretação dos acentos.
3. Adaptar mapeamento MIDI no Logic e Addictive Drums 2.
4. Configurar sincronização doméstica no High Sierra.

- Analisador RMS por janelas de 1 segundo: silêncio/suave/médio/forte, somente relatório; ainda não muda a performance MIDI.
