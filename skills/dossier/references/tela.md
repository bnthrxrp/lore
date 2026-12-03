# Tela no Dossier

A arquitetura do motor está em `motor.md`: peças comuns, moldes de cena e um montador. Tudo é função do tempo `t`.

## Por onde começar: 5 amostras de 10 s

Antes de desenhar o vídeo inteiro, o Bond passou por uma rodada de 5 amostras de 10 s, cada uma de um momento diferente (abertura, bastidor, números, cultura do fã, clímax). A linha visual foi aprovada nelas, e só depois veio o resto. Faça o mesmo: amostra antes de vídeo.

## Moldes

| Molde | O que é | Quando |
|---|---|---|
| `cheia` | foto, still ou trecho em tela cheia; retrato vira painel; texto sobreposto em 8 posições | o padrão (107 fotos e 61 trechos no Bond) |
| `faixas` | 2 a 6 imagens em tiras inclinadas | grupos de pessoas, atores, trio do MI6 |
| `codigo` | painel de peças com ícones de traço | uma lista que o vídeo monta e depois desmonta |
| `pendulo` | o mecanismo do vídeo desenhado | as viradas do pêndulo |
| `barras`, `linha`, `mapa` | gráfico, linha do tempo, mapa GeoJSON | números comparados, datas, lugares |
| `some` | o carro invisível: a imagem some e volta | um momento icônico só da franquia |
| `am` | os respiros com cena e áudio original | 6 a 8 vezes no vídeo |
| `cap` | cartão de capítulo | 6 capítulos |

## Como a foto entra

O molde de fundo decide pelo formato:

| Fonte | Como entra |
|---|---|
| Foto horizontal | tela cheia, aproximando de 104 para 111% ao longo da cena, deslizando 3% para o lado |
| Retrato (proporção menor que 1,25) | painel de altura cheia, de 700 a 900 px de largura, bordas esfumadas em 150 px, sobre o fundo borrado da mesma foto |
| Retrato pequeno (menos de 860 px de altura) | cartão com borda, sombra e leve inclinação, entrando 0,25 s depois da cena, sobre o fundo borrado |
| Trecho de 720p ou mais | tela cheia, escurecido pelo tom do bloco |
| Trecho abaixo de 720p | janela nítida de cerca de 1090 px sobre o próprio trecho borrado em 26 px e escurecido em 62% |

O fundo borrado é a própria imagem com blur de 4 px, brilho de 0,4 e saturação de 0,7, ampliada a 130% e deslizando devagar. Por isso a tela nunca tem fundo de cor chapada: o fundo continua sendo o assunto, sem disputar com ele.

Use o filtro com `assado()`, que filtra uma vez só e guarda. Filtro aplicado a cada quadro deixa o render lento.

## Texto

- **Uma ideia por tela**: 1 palavra-chave ou número grande (g1, 168 px) e no máximo 1 linha de apoio (g3, 72 px).
- **8 posições**: sd (cima direita), me, md, c (meio), ie, id, bc (baixo), tc. Alterne: nunca duas cenas seguidas com texto à esquerda e foto à direita.
- **Véu**: mancha radial escura só atrás do bloco de texto (`veu`, alfa 0,74). O resto da foto fica visível.
- **Tipografia cinética**: cada linha entra no tempo da palavra (`em: T(frase, 'palavra')`), subindo de trás de uma máscara.
- **Destaques**: `*` no início pinta de vermelho `#FF7A66` (com sombra, contraste acima de 4,5:1). `_` pinta de âmbar `#E3A72F`. Só no destaque.
- **Número**: `N([de, até, casas])` sobe até o valor com o tique do contador. Prefixo e unidade em texto pequeno.
- Margem de 96 px. Nada importante abaixo de y 985: a barra de crédito vai de 1000 a 1045.

## Um tom por bloco (T13)

Cada bloco do roteiro ganha um tom, aplicado sobre o quadro pronto (`tomFinal`): tinta em soft-light, dessaturação, vinheta, brilho da foto e transição padrão. Dois vizinhos nunca repetem o tom. Tons do Bond, em ordem:

| Bloco | Tom | Acento | Tinta | Dessat. | Vinheta | Transição |
|---|---|---|---|---|---|---|
| B01 | intriga | #8FB8DE | #1d4470 · 0,40 | 0,15 | 0,60 | corta |
| B02 | origem | #D8B37A | #b07a3a · 0,38 | 0,30 | 0,45 | funde |
| B03 | engenho | #E3A72F | nenhuma | 0,78 | 0,55 | corta |
| B04 | triunfo | #F0C24A | #d49a1e · 0,40 | 0 | 0,40 | passa |
| B05 | atrito | #7FC7A9 | #1f5a4c · 0,40 | 0,35 | 0,60 | corta |
| B06 | estabilidade | #EDE6D6 | #8a6a4a · 0,18 | 0,20 | 0,40 | funde |
| B07 | festa | #FF9A4D | #ff7a2a · 0,20 | 0 | 0,30 | empurra |
| B08 | ressaca | #B8A999 | #5a4a3a · 0,30 | 0,62 | 0,60 | funde |
| B09 | retomada | #8FB8DE | #2a5f9a · 0,34 | 0,10 | 0,45 | passa |
| B10 | nostalgia (linhas de TV) | #E08AB4 | #8a2f6a · 0,26 | 0,10 | 0,50 | corta |
| B11 | excesso | #6FD3E0 | #1aa0b8 · 0,32 | 0 | 0,40 | passa |
| B12 | ruptura | #FF7A66 | nenhuma | 0,86 | 0,65 | corta |
| B13 | luto | #A9B0B8 | #101830 · 0,45 | 0,55 | 0,80 | funde |
| B14 | frieza | #9DB3C9 | #4a6a8a · 0,34 | 0,40 | 0,35 | passa |
| B15 | expectativa | #E3A72F | #e39a2f · 0,26 | 0,05 | 0,45 | funde |
| B16 | síntese | #EDE6D6 | nenhuma | 0,25 | 0,50 | funde |

Para outra franquia, dê nome ao sentimento de cada bloco primeiro e depois escolha a cor. Os nomes valem mais que os números. Como montar a tabela:

1. Leia o mapa de blocos e dê a cada um uma palavra de sentimento (origem, triunfo, ressaca, luto). Se dois vizinhos ficarem com a mesma palavra, o problema é do roteiro: falta virada entre eles.
2. Escolha o par de cores:
   - **acento**: a cor do destaque e da linha da transição;
   - **tinta**: a cor que tinge o quadro, entre 0,18 e 0,45.
   - Calor (âmbar, laranja) serve para subida e festa. Frio (azul, cinza) serve para intriga, pausa e frieza. Escuro com dessaturação alta serve para ruptura e luto.
3. Faixas usadas no Bond:
   - dessaturação de 0 (euforia) a 0,86 (ruptura);
   - vinheta de 0,30 a 0,80;
   - brilho da foto de 0,62 a 0,94.
   - Os extremos ficam guardados para os 2 ou 3 blocos mais fortes.
4. Transição padrão:
   - **corta**: intriga e choque;
   - **funde**: tempo passando e luto;
   - **passa**: virada para cima;
   - **empurra**: festa.
5. Um efeito de época (linhas de TV, retícula de revista, grão mais forte) no máximo em 1 ou 2 blocos, onde a época é o assunto.

## Movimento

- **Câmera calma**: toda cena deriva devagar (zoom de cerca de 7% e deslize de 3% ao longo da cena). É quase imperceptível, mas a tela nunca fica parada.
- **Peças se mexem na deixa da voz**: texto, número, cartão e risco entram na palavra.
- **Movimento forte só em cerca de 12 cenas**, mais frequentes do meio para o fim. Exemplos: abertura, cano da arma, DB5, carro invisível, morte de Bond, anúncio. Sem tremor e sem chicote em série.
- **Soco de zoom** (`soco: tempo`): +14% em 0,45 s, numa palavra exata. Use pouco.
- **Borrão de movimento**: 4 subamostras por quadro, e 8 onde há movimento forte.
- **Grão**: overlay de 7% em todo quadro, mais a vinheta do tom.

## Transições

| Nome | Duração | Efeito |
|---|---|---|
| corta | 0 | corte |
| funde | 0,5 s | fusão |
| passa | 0,6 s | cortina diagonal com uma linha da cor do tom |
| empurra | 0,7 s | a nova cena empurra a anterior para o lado |
| sobe | 0,7 s | a nova cena sobe (usada nas marcas de bloco) |
| iris | 0,9 s | círculo que abre com as raias do cano; a assinatura do Bond |

A lista acima é fechada: o motor só conhece essas seis. A exceção é **uma assinatura por franquia**, uma transição nova desenhada para ela:
- No Bond foi a íris do cano, usada na abertura de cada ator novo.
- Procure o gesto visual que o fã reconhece sem ler nada. Exemplos: a cortina lateral de Star Wars, o mapa que se desenha no GTA, a linha do tempo que se ramifica na Marvel.
- Escreva a assinatura no montador como mais um tipo de transição, com a duração dela.
- Mostre a assinatura numa das 5 amostras antes de usar no vídeo.
- Use em 5 a 7 momentos de mesmo tipo (cada ator novo, cada era), nunca como transição comum.

**Corte pela forma**, uma vez por bloco na virada de assunto: um objeto cresce e vira a imagem seguinte (a etiqueta vira o cano, a célula da grade vira a foto). **Cortina** só nas grandes viradas, no máximo 4 no vídeo.

## Moldura fixa

- **Marca e código do episódio** (por exemplo EP-003).
- **Capítulo** no topo, centralizado, em mono cinza.
- **Crédito** da imagem na barra, montado sozinho a partir das mídias da cena, com até 108 caracteres e "e outros" quando passa.
- **Régua de anos** de 1952 a 2028 no canto inferior direito. O losango âmbar anda até o ano da cena (`ano:`).
- **Marca de bloco** na virada de assunto: linha da cor do tom e rótulo em mono ("OS TRÊS SÍMBOLOS", "O CARRO INVISÍVEL") por 4,4 s, com carimbo. Abertura de capítulo usa o cartão `cap`.

## Padrões das amostras para reaproveitar

| Padrão | Onde usar |
|---|---|
| Fila de retratos que vira linha do tempo | os atores, o elenco fixo, os produtores |
| Contador com grade (cada unidade desenhada) | bilheteria, cópias vendidas, unidades fabricadas |
| Recorte de matéria em parallax | jornal, revista, citação com veículo e data |
| Letreiro que vira grade (itens correm e se organizam, alguns acendem) | títulos nacionais, filmografia, prêmios |
| Lista riscada | quando a franquia quebra as próprias regras |
| Cartão de still que desliza e gira de leve | quando a fala cita uma cena |
