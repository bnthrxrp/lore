# Som no Dossier

No episódio de Bond, o som tinha três peças: um script que abre os respiros na voz, um que sintetiza a cama (versão independente em `scripts/cama.py`) e um que faz a mixagem final.

## Respiros com áudio original

- A voz não é regravada. O script de respiros corta a narração no meio do intervalo entre duas frases e abre o respiro ali, gerando uma voz nova e os tempos por palavra deslocados. Se a voz for remontada depois, os respiros somem: rode o script de novo.
- O Bond teve 8 respiros, 59,2 s ao todo, de 4 a 10,6 s cada, nos momentos que o fã reconhece de ouvido:
  - o cano da arma com o tema;
  - "Bond. James Bond.";
  - o DB5 com o tema;
  - M chamando Bond de "relíquia da Guerra Fria";
  - "pareço me importar?";
  - a morte de M;
  - a morte de Bond;
  - o anúncio do Pattinson.
- O tema clássico só toca nos respiros e em 3 aberturas de capítulo curtas (cerca de 3,5 s), sempre com fade, sem voz por cima.
- Cuidado: quando o intervalo original entre frases tem menos de 0,1 s, confira de ouvido se não ficou estalo ou sílaba cortada.
- Os capítulos do YouTube usam os tempos do vídeo final, que ficou 59,2 s mais longo que a voz.

## Cama e efeitos

- **Cama original de espionagem**, sintetizada (`scripts/cama.py`): lá menor, 92 bpm, baixo em pulso, pad e vibrafone, sem a melodia do tema.
  - Com fala, fica 24 dB abaixo da voz.
  - Nos respiros, 17 dB abaixo, com um pouco de sala.
- **Efeitos**: só papel, tique, risco e carimbo, 15 dB abaixo da voz, gerados a partir das cenas (cada transição e cada carimbo pede o seu).
  - Os 85 whoosh, 6 cofres, 5 sobes, 4 sustos e 1 desce saíram na segunda versão, depois da primeira revisão.

## Mix e master

- **Voz**: passa-altas de 70 Hz e compressão leve de 2:1.
- **Trechos de filme e tema**: entram no nível ativo da voz, não pelo pico. Por isso a cena escura e baixa da morte de M não ficou sumida.
- **Master**: +9,8 dB com limitador suave que olha à frente.
- **Medido no arquivo final, já em AAC**: o QC de áudio (por exemplo `audio_qc.py --strict`, de [audio-mixing-mastering-video](https://github.com/bnthrxrp/audio-mixing-mastering-video)) deu -15,4 LUFS, -2,4 dBTP, sem clipping. A voz ficou cerca de 24 dB acima do fundo.

## Legendas

- Fala em inglês: legenda em português, transcrita com Whisper large-v3 num arquivo `.ass`. Ela é queimada só nas partes que têm essas falas, na junção final.
- Dentro de janela de filme, a legenda vai dentro da janela. Se o vídeo oficial já traz letreiro queimado, a legenda sobe para o alto da tela.

## Content ID

Trecho com áudio original e tema é o maior risco. Se o YouTube marcar, a orientação é silenciar a música no Studio, não contestar. Registre a decisão no arquivo de estado do episódio.
