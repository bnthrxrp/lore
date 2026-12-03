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
│   └── motor.md          arquitetura de um motor em canvas em que cada quadro é função de t
└── scripts/
    └── cama.py           cama de suspense original (lá menor, 92 bpm), com ducking opcional sob a voz
```

## Instalação

```bash
git clone https://github.com/bnthrxrp/lore.git
cp -r lore/skills/dossier ~/.claude/skills/
```

Depois é só pedir ao Claude Code um vídeo longo sobre uma franquia, ou dizer "isso está com cara de slide". A skill carrega sozinha. O nome interno dela continua `dossier`, então a pasta instalada tem esse nome.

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

**Lore. Long-form documentaries that play like cinema, not slides.** A Claude Code skill for narrated, faceless YouTube videos of 10+ minutes about film, TV and game franchises. It packs the method behind a 24-minute James Bond franchise documentary (211 scenes, 16 blocks, 49 official clips) into six stages: story, archive, voice-locked staging, screen, sound and final check. The story moves by questions (every block pays one and opens the next); the screen behaves like cinema (real footage, 2–3 moving layers, one tone per block). It includes `cama.py`, an original suspense music bed (A minor, 92 bpm) that can duck itself under a narration track.

Install with `git clone https://github.com/bnthrxrp/lore.git` and `cp -r lore/skills/dossier ~/.claude/skills/`. The skill keeps its internal name `dossier`. It is written in Brazilian Portuguese. Bond is a case study only; no franchise footage, logos or music are included. MIT licensed.
