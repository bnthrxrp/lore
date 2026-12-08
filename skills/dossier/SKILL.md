---
name: dossier
description: Padrão para vídeo longo narrado (documentário de franquia de cinema, TV ou games) que prende pela história e parece cinema, não slide. Use sempre que for planejar, roteirizar, encenar, montar, mixar ou revisar um vídeo longo de 10 minutos ou mais para canal narrado ou faceless. Também quando o pedido for "não quero cara de slide", "tela muito parada", "fundo sem graça", "a história não prende", ou quando um rascunho parecer aula de apresentação. Não serve para Shorts.
---

# Dossier

Este padrão saiu de um documentário de franquia sobre James Bond: 24:24, 211 cenas, 16 blocos e 49 trechos oficiais. O vídeo agradou pela história e pelo acabamento. Esta skill descreve o que foi feito, para repetir em qualquer franquia.

Dois motivos fazem o vídeo funcionar:

1. **A história anda por perguntas.** Uma anomalia abre o vídeo. Cada bloco paga uma pergunta e abre a próxima, e toda promessa do título, da capa e do gancho tem um bloco que a paga.
2. **A tela é cinema, não slide.** A imagem real domina, sempre há 2 ou 3 camadas em movimento, o texto se resume a uma ideia por tela, e cada bloco tem um tom de cor próprio.

Quase todo o resto é consequência dessas duas decisões.

## Antes de começar

- O roteiro parte de um método de vídeo longo: dossiê de fatos, hook, mapa de blocos e auditoria. Esta skill só acrescenta o que o Bond provou.
- O material real (fotos, stills, trailers, trechos oficiais) vem de um acervo organizado por bloco, com crédito de cada peça.
- Regras que valem para todo o vídeo:
  - nada gerado por IA que pareça cena, personagem, capa ou logo;
  - mapa sempre a partir de dados geográficos reais (GeoJSON);
  - sem travessão, meia-risca nem reticências na fala e na tela;
  - a fala não cita a Wikipedia; a fonte vai na tela e na descrição;
  - citação em língua estrangeira vai traduzida;
  - o tema musical da franquia só toca nos respiros, sem voz por cima.

## As seis etapas

### 1. História (detalhes em `references/historia.md`)

- **Fato quente com data no quadro 0.** É o acontecimento mais recente e concreto da franquia: anúncio, estreia, recorde, cancelamento, venda, processo. Numa franquia parada, o fato quente pode ser a própria pausa, desde que venha com data e número ("desde dezembro de 2019, nenhum filme"). Antes de escrever, confira se o fato ainda vale hoje.
- **Anomalia em uma frase.** Dê nota de 0 a 1 a cada candidata em quatro critérios e escolha a maior soma:
  - **colisão**: dois fatos verdadeiros que parecem não caber juntos;
  - **leigo**: quem não é fã entende em uma frase;
  - **imagem**: dá para mostrar com material real;
  - **entregável**: o vídeo consegue responder com fonte. No Bond: "o código que parece lei nasceu no improviso e sobreviveu porque foi quebrado no auge".
- **Pergunta-mestra** que só o arco inteiro responde. Separe uma resposta esperada e uma ressalva do que ainda é leitura editorial.
- **Um mecanismo que volta.** No Bond foi o pêndulo: a série muda quando o sucesso sai do controle, não quando fracassa. Ele aparece no gancho, é nomeado no meio (uma frase de 2008 de um dos produtores) e paga o título no fecho.
- **Gente decidindo, com algo a perder.** Um nome por fase: Lazenby larga sete filmes, Brosnan espera nove anos, Craig recusa pintar o cabelo, os Broccoli entregam o controle. Sem isso, o vídeo vira crônica de "e depois".
- **Blocos de 1,5 a 2 minutos.** Cada um traz fatos novos e termina numa pergunta concreta, que é paga na primeira frase do bloco seguinte. Nenhum bloco fica sem fato novo, fora o fecho.
- **Registro de promessas.** Cada promessa do título, da capa e do gancho tem bloco e minuto onde é paga. A auditoria confere todas.

### 2. Acervo

- Para cada bloco, a peça real que mostra o que a fala diz. O Bond usou 107 cenas de foto ou still e 61 de trecho de filme ou trailer.
- O tamanho da fonte decide como ela entra:
  - trecho com 720p ou mais pode ocupar a tela cheia;
  - abaixo de 720p, entra numa janela nítida sobre a própria imagem borrada.
- Trecho com fala vai em velocidade real, com contexto antes e depois. B-roll de trailer pode ir em câmera lenta.
- Como juntar tudo, com registro de licença e crédito de cada peça, está em `references/acervo.md`. Fotos livres: `scripts/commons.py`. Trailers de canal oficial, com trava de `channel_id`: `scripts/oficiais.py`. Cortes de plano limpo, sem tarja, e stills: `scripts/cortes.py`.

### 3. Encenação presa à voz

- Cada cena começa numa frase ou numa palavra da narração gravada, com tempos por palavra (`scripts/voz_tempos.py`, Whisper com tempo por palavra, alinhado ao texto da voz). Ela entra 0,3 s antes da palavra, e a primeira cena começa no quadro 0.
- A deixa é a palavra como está escrita no texto da voz. Se a narração tem "64", a deixa é `'64'`. Se tem "seis", a deixa é `'seis'`. Número por extenso: use a primeira palavra dele. O motor aceita o começo da palavra e avisa quando não acha.
- Num motor desse tipo, a encenação fica escrita assim:

```js
// C = foto, V = trecho; P = texto grande, A = linha de apoio, N = número; '_' pinta de âmbar, '*' de vermelho
C(2, 'ator', 'c', [P('_IMPROVISO', T(3, 'improviso')), A('O QUE PARECE SAGRADO', T(3, 'quase'))], { tr: 'passa', foco: [.4, .35] });
V(4, 'abertura', 'id', [P('_20 MINUTOS', T(4, 'vinte')), A('E ETIQUETAS DE PREÇO', T(4, 'etiquetas'))], { faixa: [0, .4], z: 1.2, ano: 1962, tr: 'iris' });
C(6, 'musico', 'me', [N([0, 6, 0], T(6, 'seis'), { pre: '£ ', uni: 'E UM MAÇO DE CIGARROS' })], { lado: 'd', fundo: 'estudio', nome: 'GUITARRISTA, EM 1989' });
```

  O primeiro argumento é o índice da frase em que a cena começa. Depois vêm a mídia, a posição do texto, os itens de texto com a deixa de cada um (`T(frase, 'palavra')`), e as opções: transição (`tr`), foco da imagem, ano da régua, `faixa` do trecho (de 0 a 1), lado do painel, fundo borrado de outra imagem e `nome` (legenda da pessoa). A arquitetura completa está em `references/motor.md`.
- Cada número, nome ou rótulo entra na deixa exata da palavra.
- Cena com menos de 0,8 s é erro.
- Uma tela é uma ideia: no máximo 1 palavra-chave ou número grande e 1 linha de apoio. A tela não repete a frase narrada. Ela mostra o fato que a frase carrega.
- Ritmo do Bond: 211 cenas em 24 minutos, cerca de 7 s por cena. Não existe meta de cortes por minuto. A cena dura o que a frase ou a ação do filme pede.

### 4. Tela (detalhes em `references/tela.md`)

O que tirou o vídeo da cara de slide:

| Slide | Dossier |
|---|---|
| Fundo, título e foto entram e param | 2 ou 3 camadas sempre se mexendo: fundo, peça central, texto |
| Fundo de cor chapada | Fundo é a própria imagem real, borrada e escurecida, ou o trailer em câmera lenta |
| Foto vertical colada no meio | Painel de altura cheia com as bordas esfumadas sobre o fundo borrado. Foto pequena vira cartão inclinado com sombra |
| Caixa escura atrás do texto | Véu radial só atrás do texto, em uma de 8 posições. A foto continua visível |
| Texto inteiro de uma vez | Tipografia cinética, palavra por palavra no ritmo da fala, com vermelho e âmbar só no destaque |
| Número escrito | Número que sobe, com grade, barra ou linha do tempo se construindo |
| Corte seco sempre igual | Transição escolhida pelo tom do bloco: corta, funde, passa, empurra, sobe ou íris |
| Mesma cor o vídeo todo | Um tom por bloco (tinta, dessaturação, vinheta, brilho), nunca igual ao do vizinho |
| Câmera parada ou chacoalhando | Deriva lenta em toda cena. Movimento forte só em cerca de 12 momentos |
| Imagem digital limpa | Grão de filme e borrão de movimento em todo quadro |

Fora disso, uma moldura fixa em todas as telas: código do episódio, capítulo no topo, crédito da imagem na barra e uma régua de anos no canto que anda até a época de cada cena.

### 5. Som (detalhes em `references/som.md`)

- **Respiros.** 8 pontos, 59 s no total: a narração para e o áudio original do filme entra. Sempre em fim de frase. Escolha os momentos que o fã reconhece de ouvido.
- **Cama.** Original, sintetizada, sem a melodia do tema. Fica 24 dB abaixo da voz quando há fala e 17 dB abaixo nos respiros. O gerador está em `scripts/cama.py`.
- **Efeitos.** Só papel, tique, risco e carimbo, 15 dB abaixo da voz. Os efeitos de "uau" (whoosh, susto, cofre) saíram depois da primeira revisão: soavam baratos.
- **Master.** Por volta de -15 LUFS, pico em -2 dBTP, medido no arquivo final já comprimido.
- **Fala estrangeira.** Legenda traduzida queimada.

### 6. Conferência antes de mostrar

- Âncoras: toda palavra usada como deixa existe na voz (`scripts/voz_tempos.py voz.wav --usa voz.json --deixas cenas.js`).
- Folha de contato com 1 quadro a cada 30 s. Olhe tudo antes de dizer que está pronto.
- Para aprovação, mostre 4 telas 1920x1080 ou uma prévia em 540p da abertura. Quem aprova costuma ver no celular.
- Final: `scripts/confere.py final.mp4 --abertura 30` roda `freezedetect`, `mpdecimate` e loudness (-15 LUFS, pico até -2 dBTP) e faz a folha geral e a da abertura, 2 quadros por segundo. Os primeiros 30 s são conferidos quadro a quadro.
- Os 0 a 30 s são portão: o gancho é aprovado antes de pagar a voz.

## O que o Bond ensinou depois de ir ao ar

- **A maior queda de retenção veio nos primeiros 14 s.** O primeiro bloco durou 79 s e a medição do texto já avisava "hook longo demais". Próximo vídeo: o fato quente e a imagem forte no quadro 0, e o gancho na janela de 80 a 95 s.
- **Cada virada de capítulo custa alguns pontos.** Abra cada capítulo com imagem forte e a pergunta já na primeira frase.
- **O fim sobe.** A promessa do gancho, paga perto do fim, segurou quem chegou lá.

## Erros que já custaram

- Câmera com tremor e chicote em série cansou: veio a regra da câmera calma.
- Efeitos de "uau" em toda transição soaram baratos: ficaram só os de papel.
- Take curto esticado travou a imagem: trecho com fala vai em velocidade real, e se a cena for maior que o take, entra mais filme.
- Hook com metalinguagem ("neste capítulo") ou longo demais: perde gente nos primeiros segundos.
- Fonte não lida tratada como verificada: a auditoria bloqueou. Fala polêmica de pessoa viva precisa de linha na tabela, com a fonte primária.
