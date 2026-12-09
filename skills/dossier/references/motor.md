# Motor de telas

O episódio de Bond foi desenhado num motor próprio em JavaScript sobre `<canvas>` e renderizado num navegador sem janela. O código não vem neste pacote. Aqui fica a arquitetura, para reconstruir em qualquer stack (canvas, Remotion, Motion Canvas, After Effects com expressões).

## Regra de ouro: tudo é função do tempo

Cada quadro é `desenha(t)`, e `t` é o segundo do vídeo. Não há estado guardado de um quadro para o outro: animação, câmera, grão e transição saem de `t`. Com isso:

- qualquer quadro pode ser renderizado sozinho, fora de ordem e em paralelo;
- a prévia de 1 quadro a cada 30 s sai em segundos;
- o render pode ser dividido em pedaços e colado depois **pelo número do quadro**, não pela ordem de chegada.

## Camadas

1. **Peças comuns.** Easing, véu radial, grão, vinheta, tipografia cinética, número que sobe, fundo borrado, cartão inclinado, régua de anos, crédito da imagem. Filtro caro (blur, saturação) é aplicado uma vez e guardado (`assado()`), nunca a cada quadro.
2. **Moldes de cena.** Uma lista fechada: `cheia` (foto ou trecho em tela cheia; retrato vira painel), `faixas`, `codigo`, `pendulo` (o mecanismo da história desenhado), `barras`, `linha`, `mapa` (GeoJSON), `some`, `am` (respiro com áudio original) e `cap` (cartão de capítulo). Cada molde recebe a cena e o tempo local dela e desenha.
3. **Montador.** Recebe a lista de cenas, calcula início e fim de cada uma a partir dos tempos da voz, aplica a transição entre vizinhas, o tom do bloco por cima do quadro pronto e a moldura fixa. Também gera a lista de efeitos sonoros (cada transição e cada carimbo pede o seu).

## Linguagem das cenas

```js
C(frase, midia, posicao, itens, opcoes)   // cena com foto ou still
V(frase, trecho, posicao, itens, opcoes)  // cena com trecho de vídeo
P(texto, deixa)   // palavra-chave grande
A(texto, deixa)   // linha de apoio
N(numeros, deixa, { pre, uni })   // número que sobe
T(frase, 'palavra')   // deixa: o instante exato em que a palavra é dita
```

- `frase` é o índice da frase na narração. A cena entra 0,3 s antes dela.
- `posicao` é uma das 8 posições do texto (`c`, `me`, `md`, `id`, ...).
- Marcas no texto: `_` pinta de âmbar, `*` de vermelho.
- Opções comuns: `tr` (transição: corta, funde, passa, empurra, sobe, íris ou a assinatura da franquia), `foco` (ponto da imagem que não pode sair do quadro), `ano` (régua), `faixa` (pedaço do trecho, de 0 a 1), `z` (zoom), `lado` (painel à esquerda ou à direita), `fundo` (outra imagem borrada atrás), `nome` (legenda da pessoa), `soco` (zoom rápido numa palavra), `tom` (sobrescreve o tom do bloco).

## Voz e tempos

- A narração vem de TTS ou de gravação. O Whisper com `word_timestamps` dá início e fim de cada palavra.
- Um arquivo de voz guarda frases e palavras com tempos. O motor procura cada deixa pelo começo da palavra e avisa quando não acha.
- Depois que os respiros são abertos na voz, os tempos são deslocados e o arquivo de voz é regravado.

## Render

1. Abra a página do vídeo num navegador sem janela (Chrome com GPU, por Puppeteer ou Playwright).
2. Para cada quadro: `desenha(t)` e, depois, a captura do canvas (WebCodecs ou `toBlob`).
3. Divida o render em pedaços e guarde cada um. Se cair, recomece do pedaço que faltou.
4. Junte os pedaços pelo número, ponha a mixagem com ffmpeg e queime as legendas só onde há fala estrangeira.
5. Confira: folha de contato, `freezedetect`, `mpdecimate` e medição de loudness no arquivo final.

## Arquivos de um episódio

| Arquivo | O que guarda |
|---|---|
| tese e pacote | a página aprovada antes do texto: tese, provas, títulos e capas |
| roteiro e dossiê | texto da voz, tabela de fatos, lista de decisões, relatório do portão |
| leituras | previsão escrita antes de publicar e as leituras de 24 h, 72 h, 7 d e 14 d |
| voz | áudio da narração com respiros, mais frases e palavras com tempos |
| cenas | a encenação na linguagem acima, uma linha por cena |
| acervo | fotos, stills e trechos oficiais organizados por bloco, com crédito |
| som | respiros, cama, efeitos e mixagem |
| estado | o que foi aprovado, o que falta, decisões de Content ID |
