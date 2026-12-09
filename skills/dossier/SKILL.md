---
name: dossier
description: Método para vídeo longo narrado (documentário de franquia de cinema, TV ou games) que prende pela história e parece cinema, não slide. Use sempre que for escolher tema, definir tese, título e capa, pesquisar, roteirizar, revisar roteiro, encenar, montar, mixar ou ler o resultado de um vídeo longo de 10 minutos ou mais para canal narrado ou faceless. Também quando o pedido for "a história não prende", "o roteiro virou resumo da pesquisa", "que título ou capa usar", "revisa esse roteiro antes da voz", "não quero cara de slide", "tela muito parada", ou quando um rascunho parecer cronologia ou aula de apresentação. Não serve para Shorts.
---

# Dossier

Este método saiu de um documentário de franquia sobre James Bond (24:24, 211 cenas, 16 blocos, 49 trechos oficiais) e de uma auditoria que o comparou com outros sete do mesmo canal para descobrir por que ele foi o que escalou.

O que a comparação mostrou, em ordem de peso:

1. **O pacote vem antes do roteiro.** O Bond escalou pelo clique do primeiro dia; a retenção dele é a quarta entre os oito. Quatro vídeos seguintes foram mostrados a milhares de pessoas e menos de 2% clicaram. Tema, título e capa são o primeiro gargalo.
2. **O roteiro precisa de uma tese, e a tese precisa ser paga.** Os roteiros que prenderam dão ao espectador, antes de 1:00, uma frase para testar nos blocos seguintes, e voltam a ela no miolo com a fala de quem decidiu. Os que perderam gente eram a pesquisa em ordem cronológica.
3. **A tela é cinema, não slide.** Imagem real, 2 ou 3 camadas em movimento, uma ideia por tela, um tom de cor por bloco.

Mais regra não melhorou roteiro nenhum. Por isso a parte de história cabe em um arquivo, a revisão é feita por um leitor que não conhece as regras do autor, e regra nova entra como hipótese (`references/leituras.md`).

## A ordem do trabalho

| # | Etapa | Sai dela | Quem aprova |
|---|---|---|---|
| 0 | Tema | Uma linha: a notícia, o dia, por que interessa a quem não é fã | Dono do canal |
| 1 | Pesquisa | Tabela de fatos, lista de decisões, lista de anomalias | |
| 2 | Tese e pacote | Uma página: tese, três provas, pergunta em dois tempos, três títulos, duas capas | **Dono do canal. Única aprovação humana de texto antes da voz** |
| 3 | Mapa e escrita | O roteiro inteiro, de um autor, em uma passada | |
| 4 | Checagem de fato | Veredito por frase, sem redação pronta | |
| 5 | Portão narrativo | Aprovado, devolvido ou reprovado, com frases citadas | Leitor frio |
| 6 | Portão de pacote | Dois títulos e duas capas para o teste | Leitor frio |
| 7 | Voz | Uma leva. Depois disso o texto só muda por erro de fato | |
| 8 a 12 | Acervo, encenação, tela, som, conferência | O vídeo | Dono do canal, na prévia |
| 13 | Publicação | Teste A/B ligado e previsão escrita | |
| 14 | Leituras | 24 h, 72 h, 7 d, 14 d | |

Acervo e peças de tela podem começar quando a etapa 5 aprova. A voz é o primeiro gasto que não volta: nada é gravado antes dos dois portões.

Rodando sozinho numa sessão, as etapas 5 e 6 vão para um subagente novo, que recebe só a fala, os títulos e `references/portao.md`.

## Regras que valem para todo o vídeo

- Nada gerado por IA que pareça cena, personagem, capa ou logo.
- Mapa sempre a partir de dados geográficos reais (GeoJSON).
- Sem travessão, meia-risca nem reticências na fala e na tela.
- A fala não cita a Wikipedia. A fonte vai na tela e na descrição; a pessoa que disse vira sujeito da frase.
- Citação em língua estrangeira vai traduzida.
- O tema musical da franquia só toca nos respiros, sem voz por cima.

## Etapas 0 a 2: tema, pesquisa, tese e pacote

Detalhes em `references/tese-e-pacote.md` e em `references/historia.md`, seções 2 e 3.

- **Tema com notícia datada**, que um espectador de fora reconheça. Sem notícia, o tema espera. Confira antes quem é o público real do canal (idade e dispositivo).
- **Pesquisa sem pauta de capítulos.** Além da tabela de fatos, duas listas: decisões (pessoa, data, o que estava em jogo, o que ela disse) e anomalias (o que contraria a expectativa). A abertura e a tese saem das anomalias; os pagamentos da tese saem das decisões.
- **Tese em uma frase, que fica falsa se o nome da franquia for trocado.** No Bond: "Bond quase nunca muda no fracasso. Muda quando o sucesso sai do controle." No lugar dela pode entrar uma régua contável ("sete apostas").
- **Pergunta em dois tempos**: a do título e a que continua aberta depois que a primeira é respondida.
- **Três títulos e duas capas na mesma página**, antes do texto. O título é verdadeiro no dia da publicação e a pergunta dele tem resposta com fato no dossiê.
- **Capa em que a imagem é a prova**: uma cena-assinatura que o público já viu muitas vezes, com um texto de 2 a 4 palavras que a desmente ("NEM ERA O CONNERY" sobre o cano da arma). É hipótese de um caso; o método e os testes estão em `references/tese-e-pacote.md`, seção 4.

## Etapas 3 e 4: mapa, escrita e checagem

Detalhes em `references/historia.md`, seções 4 a 10.

- **Primeiro bloco**: um fato concreto que contraria a expectativa, uma pergunta só, provas dessa pergunta nas três primeiras frases e a tese antes de 1:00. Sem duração fixa: termina quando pergunta, prova e tese foram ditas. Três ou quatro frentes no primeiro bloco custaram de 13 a 17 pontos de retenção entre 0:30 e 1:00.
- **Miolo**: a tese é paga ao menos duas vezes entre 30% e 70%, cada vez com a fala ou a decisão de quem estava lá. Há uma pergunta aberta em cada terço.
- **Cada bloco entra por um de dois motivos**: prova a tese ou move a pergunta aberta. O resto vai para a tela ou fica no dossiê.
- **Gente decidindo, com algo a perder.** Um nome por fase, diante de uma escolha. Blocos ligados por "só que" e "por isso"; se a ligação for "e depois", falta uma decisão.
- **Ponte com objeto**: uma pergunta respondida no começo do bloco seguinte, ou uma consequência.
- **Fecho**: responde o título com fato, depois a opinião marcada, depois a pergunta ao espectador. Pedido de inscrição por último.
- **Um autor, uma passada.** Sem variantes de abertura sobre corpo travado.
- **A checagem devolve veredito** (certo, errado, sem fonte, com o fato correto e a fonte). Quem reescreve é o autor. Frase de checagem colada na fala soa depoimento.
- Não encurte frase, não corte número e não encurte o gancho para "dar ritmo": nenhum dos três mostrou efeito.

## Etapas 5 e 6: os dois portões, antes da voz

Detalhes em `references/portao.md`. Medidas em `scripts/fala.py`.

| Portão narrativo | Reprova quando |
|---|---|
| G1 Chave de leitura antes de 1:00 | Não há frase, ou ela serve para qualquer franquia |
| G2 A chave volta no miolo | Menos de duas voltas entre 30% e 70% com fato novo |
| G3 Pergunta aberta em cada terço | Algum terço sem pergunta citável |
| G4 Primeiro bloco em uma linha | O bloco abre uma segunda frente, sem ligação com a primeira |

| Portão de pacote, por título | Reprova quando |
|---|---|
| K1 Verdadeiro no dia | Afirma o que não ocorreu ou o que o vídeo não traz |
| K2 Pergunta dita no primeiro bloco | A pergunta falada é outra |
| K3 Respondida com fato | Resposta genérica ou ausente |
| K4 Existia antes da escrita | Título criado depois do texto |
| K5 Quem não é fã entende | Nome secundário, sigla, jargão |

O leitor cita a frase e a posição em % das palavras, não dá nota e não reescreve. Duas voltas; a segunda reprovação pelo mesmo critério devolve o trabalho à página de tese.

```
python3 scripts/fala.py roteiro.md --chave "sai do controle|precisava mudar"
python3 scripts/fala.py roteiro.md --so-fala > fala.txt
```

## Etapa 8: acervo

- Para cada bloco, a peça real que mostra o que a fala diz. O Bond usou 107 cenas de foto ou still e 61 de trecho de filme ou trailer.
- O tamanho da fonte decide como ela entra: trecho com 720p ou mais pode ocupar a tela cheia; abaixo disso, entra numa janela nítida sobre a própria imagem borrada.
- Trecho com fala vai em velocidade real, com contexto antes e depois. B-roll de trailer pode ir em câmera lenta.
- Como juntar tudo, com licença e crédito de cada peça, está em `references/acervo.md`. Fotos livres: `scripts/commons.py`. Trailers de canal oficial, com trava de `channel_id`: `scripts/oficiais.py`. Cortes de plano limpo e stills: `scripts/cortes.py`.

## Etapa 9: encenação presa à voz

- Cada cena começa numa frase ou numa palavra da narração gravada, com tempos por palavra (`scripts/voz_tempos.py`). Ela entra 0,3 s antes da palavra, e a primeira cena começa no quadro 0.
- A deixa é a palavra como está escrita no texto da voz. Se a narração tem "64", a deixa é `'64'`. Se tem "seis", a deixa é `'seis'`. O motor aceita o começo da palavra e avisa quando não acha.
- Num motor desse tipo, a encenação fica escrita assim:

```js
// C = foto, V = trecho; P = texto grande, A = linha de apoio, N = número; '_' pinta de âmbar, '*' de vermelho
C(2, 'ator', 'c', [P('_IMPROVISO', T(3, 'improviso')), A('O QUE PARECE SAGRADO', T(3, 'quase'))], { tr: 'passa', foco: [.4, .35] });
V(4, 'abertura', 'id', [P('_20 MINUTOS', T(4, 'vinte')), A('E ETIQUETAS DE PREÇO', T(4, 'etiquetas'))], { faixa: [0, .4], z: 1.2, ano: 1962, tr: 'iris' });
C(6, 'musico', 'me', [N([0, 6, 0], T(6, 'seis'), { pre: '£ ', uni: 'E UM MAÇO DE CIGARROS' })], { lado: 'd', fundo: 'estudio', nome: 'GUITARRISTA, EM 1989' });
```

  O primeiro argumento é o índice da frase em que a cena começa. Depois vêm a mídia, a posição do texto, os itens de texto com a deixa de cada um (`T(frase, 'palavra')`) e as opções. A arquitetura completa está em `references/motor.md`.
- Cada número, nome ou rótulo entra na deixa exata da palavra. Cena com menos de 0,8 s é erro.
- Uma tela é uma ideia: no máximo 1 palavra-chave ou número grande e 1 linha de apoio. A tela mostra o fato que a frase carrega, sem repetir a frase.
- Ritmo do Bond: 211 cenas em 24 minutos, cerca de 7 s por cena. Não existe meta de cortes por minuto.
- **O quadro 0 mostra o fato da abertura, e a tela da tese fica legível em TV.** As primeiras provas são as telas mais importantes do vídeo.

## Etapa 10: tela (detalhes em `references/tela.md`)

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

## Etapa 11: som (detalhes em `references/som.md`)

- **Respiros.** 8 pontos, 59 s no total: a narração para e o áudio original do filme entra. Sempre em fim de frase. Escolha os momentos que o fã reconhece de ouvido.
- **Cama.** Original, sintetizada, sem a melodia do tema. Fica 24 dB abaixo da voz quando há fala e 17 dB abaixo nos respiros (`scripts/cama.py`).
- **Efeitos.** Só papel, tique, risco e carimbo, 15 dB abaixo da voz.
- **Master.** Por volta de -15 LUFS, pico em -2 dBTP, medido no arquivo final já comprimido.
- **Fala estrangeira.** Legenda traduzida queimada.

## Etapa 12: conferência antes de mostrar

- Âncoras: toda palavra usada como deixa existe na voz (`scripts/voz_tempos.py voz.wav --usa voz.json --deixas cenas.js`).
- Folha de contato com 1 quadro a cada 30 s. Olhe tudo antes de dizer que está pronto.
- Para aprovação, mostre 4 telas 1920x1080 ou uma prévia em 540p da abertura. Confira também à distância de TV, se for onde o público assiste.
- Final: `scripts/confere.py final.mp4 --abertura 30` roda `freezedetect`, `mpdecimate` e loudness e faz a folha geral e a da abertura, 2 quadros por segundo. Os primeiros 30 s são conferidos quadro a quadro.

## Etapas 13 e 14: publicação e leituras

Detalhes em `references/leituras.md`.

- Publique com o teste A/B ligado, uma variável por rodada, e com a previsão escrita: CTR de 24 h, retenção em 0:30 e 1:00.
- O CTR do primeiro dia é o primeiro sinal. A duração média do primeiro dia não diz nada.
- Leia a curva bloco a bloco em 7 dias e marque onde a tese foi dita e paga.
- Uma observação de um vídeo vira hipótese com data de revisão. Só vira regra depois de quatro confirmações em cinco vídeos.

## O que o Bond ensinou depois de ir ao ar

- **Ele ganhou no clique.** 5,9% no primeiro dia, com uma notícia de dez dias no título. A retenção é mediana.
- **A curva só sobe onde a tese é paga**: dois blocos, os dois com a fala de um produtor confirmando a ideia.
- **A maior queda veio nos primeiros 14 s**, numa primeira frase de 39 palavras. O conserto é abrir pela frase mais curta que carregue o fato. Encurtar o bloco não resolve: os dois melhores inícios do canal têm os primeiros blocos mais longos.
- **Cada virada de capítulo custa alguns pontos.** Abra cada capítulo com imagem forte e a pergunta já na primeira frase.
- **O fim sobe.** A notícia do gancho, paga no último bloco, segurou quem chegou lá.
- **Os blocos de catálogo do meio ficaram abaixo da tendência.** É o que não se copia dele.

## Erros que já custaram

- Escrever sem tese aprovada, ou guardar a tese para o fecho.
- Criar ou trocar o título depois do texto.
- Gravar a voz antes da revisão de história: o corpo trava e só sobra mexer no gancho.
- Deixar a checagem reescrever a fala.
- Autor e revisor com o mesmo manual; revisão que dá nota em vez de citar frase.
- Regra nova a cada vídeo, sem medida.
- Câmera com tremor e chicote em série cansou: veio a regra da câmera calma.
- Efeitos de "uau" em toda transição soaram baratos: ficaram só os de papel.
- Take curto esticado travou a imagem: trecho com fala vai em velocidade real, e se a cena for maior que o take, entra mais filme.
- Fonte não lida tratada como verificada. Fala polêmica de pessoa viva precisa de linha na tabela, com a fonte primária.
