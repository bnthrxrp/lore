<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/marca/lockup-escuro.svg">
    <img src="docs/marca/lockup-claro.svg" alt="Lore" width="420">
  </picture>
</p>

<p align="center">
  <b>Documentário longo que parece cinema, não slide.</b><br>
  O método de um documentário de 24 minutos sobre a franquia 007, em seis etapas.<br>
  Skill para o Claude Code, para vídeos narrados sem rosto sobre filmes, séries e games.
</p>

<p align="center">
  <img alt="Skill para Claude Code" src="https://img.shields.io/badge/skill-Claude%20Code-4FD1B5">
  <img alt="Python 3" src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white">
  <img alt="Em português" src="https://img.shields.io/badge/idioma-PT--BR-4FD1B5">
  <a href="LICENSE"><img alt="Licença MIT" src="https://img.shields.io/badge/licen%C3%A7a-MIT-0E7C66"></a>
</p>

<p align="center">
  <img src="docs/capa.jpg" alt="Lore: etapas do método e checklist de um bloco no terminal" width="100%">
</p>

**Lore** é tudo o que uma franquia acumulou: os bastidores, as brigas, os fracassos, o que mudou de um filme para o outro. Esta skill ensina o Claude Code a contar isso em vídeo longo, narrado e sem rosto, de 10 minutos para cima, com a tela trabalhando como cinema e a história andando por perguntas.

O método saiu de um documentário de 24 minutos sobre a franquia James Bond: 211 cenas, 16 blocos e 49 clipes oficiais. Ele está dividido em seis etapas: história, arquivo, encenação travada na voz, tela, som e checagem final.

*English summary at the end.*

## Duas ideias

1. **A história anda por perguntas.** Uma anomalia abre o vídeo, cada bloco paga uma pergunta e abre a próxima, e toda promessa feita no título, na thumbnail e no gancho tem um bloco que a paga.
2. **A tela é cinema.** Imagem real domina, 2 ou 3 camadas estão sempre em movimento, uma ideia por tela e um tom de cor por bloco.

| Cara de slide | Lore |
|---|---|
| Fundo, título e foto entram e param | 2 ou 3 camadas sempre em movimento |
| Fundo de cor lisa | A própria imagem, desfocada e escurecida, ou o trailer em câmera lenta |
| Caixa escura atrás do texto | Véu radial só atrás do texto |
| A frase inteira de uma vez | Tipografia cinética no ritmo da voz |
| O mesmo corte sempre | Transição escolhida pelo tom do bloco |
| A mesma cor no vídeo todo | Um tom por bloco, que o vizinho nunca repete |

## O que vem dentro

```
skills/dossier/
├── SKILL.md              o método: 6 etapas, lições depois do lançamento, erros que custaram caro
├── references/
│   ├── historia.md       anomalia, pergunta-mestra, mecanismo recorrente, corrente de blocos, registro de promessas
│   ├── tela.md           moldes de cena, preenchimentos, véu, tipografia cinética, tom por bloco, câmera, quadro fixo
│   ├── som.md            respiros com áudio original, cama musical, efeitos, mixagem e master
│   ├── motor.md          arquitetura de um motor em canvas em que cada quadro é função de t
│   └── acervo.md         como o material real foi juntado: fotos livres, trailers oficiais, cortes limpos, procedência
└── scripts/
    ├── commons.py        fotos de licença livre do Wikimedia Commons, com licença, autor, sha1 e crédito de tela
    ├── oficiais.py       trailers só de canal oficial do YouTube (lista de channel_id), com registro de origem
    ├── cortes.py         planos limpos cortados no corte real, sem tarja preta, stills e folhas de contato
    ├── voz_tempos.py     tempo de cada palavra da narração (Whisper), alinhado ao texto, e conferência das deixas
    ├── confere.py        checagem final: folhas de contato, imagem parada, quadros repetidos, loudness
    └── cama.py           cama de suspense original (lá menor, 92 bpm), com ducking opcional sob a voz
```

## Instalação

```bash
git clone https://github.com/bnthrxrp/lore.git
cp -r lore/skills/dossier ~/.claude/skills/
```

Depois é só pedir ao Claude Code um vídeo longo sobre uma franquia, ou dizer "isso está com cara de slide". A skill carrega sozinha. O nome interno dela continua `dossier`, então a pasta instalada tem esse nome.

## De ponta a ponta

Precisa de Python 3.10+, `ffmpeg`, `yt-dlp` e Node (o YouTube pede um desafio em JavaScript), e mais:

```bash
pip install numpy pillow scipy
pip install mlx-whisper        # Mac com Apple Silicon
pip install faster-whisper     # qualquer outra máquina (CPU ou CUDA)
```

O `tesseract` é opcional (lê texto no quadro com `cortes.py --ocr`). Todo script mostra o uso com `-h`.

```bash
S=skills/dossier/scripts
export DOSSIER_CONTATO="https://url-do-seu-projeto"   # User-Agent honesto; o Commons responde 429 a cliente genérico

# 1. Fotos livres: uma linha "chave,consulta" por foto
python3 $S/commons.py alvos.csv --dir fontes/commons

# 2. Trailers oficiais, recusados se o channel_id não estiver na lista
python3 $S/oficiais.py lista.txt --canais canais.txt --confere   # confere canal e resolução antes
python3 $S/oficiais.py lista.txt --canais canais.txt --dir fontes/oficiais

# 3. Planos limpos e stills: "<nome> <arquivo> <t> <duração> [real] [maior] [still] ..."
python3 $S/cortes.py cortes.txt --folha

# 4. Tempos da narração: uma frase por linha em voz.txt
python3 $S/voz_tempos.py voz.wav --texto voz.txt
python3 $S/voz_tempos.py voz.wav --usa voz.json --deixas cenas.js

# 5. Cama sob a voz
python3 $S/cama.py --voz voz.wav --out cama_mix.wav

# 6. Renderize no seu motor e confira antes de mostrar
python3 $S/confere.py final.mp4 --abertura 30
```

Cada pasta de fonte guarda um `indice.json` com origem, licença, autor, sha1 e o crédito que vai na tela. O `confere.py` sai com erro se algo passou do ponto: trecho congelado, sequência de quadros repetidos, loudness fora de -15 LUFS ±1 ou pico real acima de -2 dBTP. O passo a passo do acervo está em [`references/acervo.md`](skills/dossier/references/acervo.md).

O motor de render está descrito em `references/motor.md` (um canvas em que cada quadro é função de t, capturado quadro a quadro), mas não vem no repositório.

## Cama musical

```bash
pip install numpy scipy
python3 skills/dossier/scripts/cama.py --dur 300 --out cama.wav
python3 skills/dossier/scripts/cama.py --voz narracao.wav --out cama_mix.wav
```

A segunda forma acompanha a voz: fica 24 dB abaixo durante a fala e 17 dB abaixo nas pausas.

## Antes de usar

- Bond entra só como estudo de caso. Nenhuma imagem, logo ou música de franquia vem no repositório.
- Clipe de fonte oficial pode levar Content ID. A orientação da skill é silenciar a música reivindicada no YouTube Studio em vez de contestar.

## Marca

<img src="docs/marca/icone.svg" alt="Ícone do Lore" width="72" align="left">

Lore é a palavra que fã usa para o universo inteiro de uma franquia, contado em ordem. O símbolo é uma folha de dossiê com a borda perfurada de película e um botão de play no meio: o arquivo que vira filme. Os arquivos estão em [`docs/marca`](docs/marca): símbolo em uma cor, para fundo escuro e claro, ícone e as versões com o nome. O nome foi desenhado a partir da [Schibsted Grotesk](https://github.com/schibsted/schibsted-grotesk) (SIL Open Font License), convertida em contornos.

<br clear="left">

## Licença

[MIT](LICENSE). Filmes, trailers, músicas e marcas citados pertencem aos seus donos.

---

## English summary

**Lore. Long-form documentaries that play like cinema, not slides.** A Claude Code skill for narrated, faceless YouTube videos of 10+ minutes about film, TV and game franchises. It packs the method behind a 24-minute James Bond franchise documentary (211 scenes, 16 blocks, 49 official clips) into six stages: story, archive, voice-locked staging, screen, sound and final check. The story moves by questions (every block pays one and opens the next); the screen behaves like cinema (real footage, 2–3 moving layers, one tone per block). It ships the archive method and end-to-end scripts: free-licensed photos from Wikimedia Commons with provenance (`commons.py`), trailers from official channels only, gated by a channel_id allowlist (`oficiais.py`), clean shots cut at real shot boundaries with letterbox removed (`cortes.py`), Whisper word timestamps aligned to the script (`voz_tempos.py`), a final check for frozen frames, repeated frames and loudness (`confere.py`), and `cama.py`, an original suspense music bed (A minor, 92 bpm) that can duck itself under a narration track. Requirements: Python 3.10+, ffmpeg, yt-dlp, Node, numpy, Pillow, scipy and mlx-whisper or faster-whisper.

Install with `git clone https://github.com/bnthrxrp/lore.git` and `cp -r lore/skills/dossier ~/.claude/skills/`. The skill keeps its internal name `dossier`. It is written in Brazilian Portuguese. Bond is a case study only; no franchise footage, logos or music are included. MIT licensed.
