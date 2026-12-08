# Acervo

Como o material real do Bond foi juntado, e como repetir em qualquer franquia. Os scripts citados estão em `scripts/` e rodam sozinhos (Python 3.10+ com numpy e Pillow, ffmpeg, yt-dlp e Node; `tesseract` opcional para o `--ocr`).

## Princípio

- Cena real e trailer valem mais que gráfico. Toda peça carrega um fato que está na fala: número, data, nome ou cena. Peça que só enfeita sai.
- Trecho oficial de filme, trailer, teaser e bastidor entra como citação curta, com crédito na tela. A decisão de usar material protegido é do dono do canal.
- Nada gerado por IA que pareça cena, personagem, capa ou logo.
- Toda peça tem registro no índice antes de entrar na encenação. Peça sem registro não entra.

## Números do Bond

| Fonte | Quantidade | Uso |
|---|---|---|
| Wikimedia Commons (foto, cartaz livre, quadro de trailer em domínio público) | 100 arquivos, 104 cenas | rosto, lugar, carro, bastidor, documento |
| YouTube (trailers e cenas) | 61 vídeos | 63 cortes em sequência de quadros e 24 trechos em velocidade real |
| Trailers em domínio público no Commons (`.webm`) | 3 | b-roll e o áudio de um respiro |
| Stills tirados dos trailers baixados | dezenas | fundo borrado, cartão inclinado |

## Pastas

```
fontes/
  oficiais/      vídeos de canal oficial (.mp4 + .info.json + .srt quando houver)
  commons/       fotos e arquivos livres + indice.json
  documentos/    páginas salvas (.htm + .png)
  folhas/        folha de quadros de cada corte (trava abaixo)
  indice.json    um registro por arquivo
video/c/<nome>/  sequências de quadros JPG prontas para o motor (12 qps)
video/c/_cortes.json
```

## Ordem de busca

1. **Trailer, teaser ou cena em canal oficial.** É o que mais rende: um trailer de 2 min dá de 3 a 6 cortes e vários stills.
2. **Still tirado desse trailer.** Mais barato e mais limpo que procurar foto de imprensa.
3. **Commons.** Rosto de pessoa real, lugar, objeto, documento antigo, cartaz em domínio público.
4. **Galeria de imprensa do estúdio** ou site de cinema que publica os stills oficiais. Anote a página, a URL e a legenda original.
5. **Documento e matéria.** Relatório anual, registro na SEC (EDGAR), comunicado, manchete. Salve a página.

Se nada servir, escreva "NÃO ENCONTRADO" no relatório com onde procurou. Nunca preencha com cartão de iniciais ou imagem genérica sem avisar.

## 1. Trailers, teasers e cenas (`scripts/oficiais.py`)

- `yt-dlp --js-runtimes node`, até 1080p, com `--write-info-json` e legendas. Sem `--js-runtimes node`, o YouTube devolve o desafio de JavaScript e o download falha ou sai pela metade.
- **Só canal oficial, conferido pelo `channel_id` do `.info.json`, não pelo nome.** Nome de canal se copia; `channel_id` não. O script apaga o arquivo se o canal não estiver na lista.
- Versão dublada oficial primeiro, quando o vídeo é para outro idioma.
- Lista de trabalho em texto, uma linha por vídeo: `<id_ou_url> <nome> | <crédito na tela>`.
- `python3 oficiais.py lista.txt --canais UCxxxx=Estudio --confere` mostra canal, resolução e duração sem baixar; sem `--confere`, baixa. Os `channel_id` podem ir num arquivo, um por linha.
- Painel ou evento (Comic-Con, D23): procure o recap oficial do estúdio. Se só existir upload de fã, anote e não baixe.
- Registre o trecho útil em segundos e o que se vê e se ouve. Trecho com fala vai com contexto antes e depois, sem cortar a frase.
- Fala em língua estrangeira pede legenda traduzida queimada. Baixe o `.srt` quando existir.

**A lição do Bond.** Dos 61 vídeos, 23 vieram do canal oficial da franquia, 17 de um canal grande de trailers clássicos e o resto de canais de fã. Deu certo, mas foi sorte: um reupload pode estar cortado, espelhado, com marca d'água ou com áudio trocado, e o crédito fica difícil de sustentar. A regra do `channel_id` veio depois e vale desde o início do próximo vídeo. Quando o oficial não existe, o trailer antigo às vezes está no Commons em domínio público (no Bond, três trailers dos anos 1960).

## 2. Cortes e stills (`scripts/cortes.py`)

O motor desenha trecho de vídeo a partir de uma pasta de JPGs a 12 qps. Isso deixa cada quadro do vídeo final ser uma função do tempo, sem decodificar vídeo durante o render.

Para cada corte você dá um nome, o arquivo, um instante `t` dentro do plano que quer e a duração máxima, numa lista de texto:

```
# <nome> <arquivo> <t> <duração> [real] [maior] [inverte] [fixa] [recorte=x,y,l,a]
jato      trailer1965   20    2.5
mergulho  trailer1965   60    3    real maior
rosto     trailer1965   95    2    still
```

`python3 cortes.py lista.txt --folha` corta tudo e já faz a folha de cada corte. Para cada linha, o script:

1. Lê 10 s em volta de `t` a 12 qps, em cinza e 96x54.
2. Acha os cortes de plano pela diferença média entre quadros vizinhos. Um quadro é corte quando a diferença passa de `max(14, 2,2 × mediana dos 3 vizinhos de cada lado + 3)`. A comparação é local de propósito: com a mediana do trecho inteiro, um chicote de câmera sobe a régua e esconde o corte que vem logo depois.
3. Fica com o plano que contém `t`, tira um quadro de cada borda (o primeiro e o último costumam ser do plano vizinho) e limita à duração pedida.
4. Mede as tarjas pretas (linha com brilho médio acima de 14, coluna acima de 10) em 10 quadros espalhados por 12 s antes e depois do corte, junta tudo e trata a tarja como simétrica. A tarja é do formato da fonte, não do plano: medida num quadro só, uma cartela de texto no meio da tela preta vira "tarja" e o corte sai recortado pela metade. Depois recorta para 16:9.
5. Sai em 1920x1080 se o recorte tem 800 px de altura ou mais; senão, 1280x720. Abaixo de 720p o motor põe o trecho numa janela sobre a própria imagem borrada.
6. Grava `<nome>/001.jpg …` e registra `[arquivo, inicio, duracao, quadros, altura]` em `_cortes.json`.

Modo real (`real` na lista ou `--real`): para trecho com fala, que toca em velocidade real a partir de `t`. A duração é a da cena mais 0,35 s (`fixa` usa a duração como está); `maior` fica só com o plano mais longo se o trecho cruzar um corte. Aceita recorte extra (`recorte=x,y,l,a` em frações) para tirar tarja de notícia ou logo de canal, e `inverte`.

Still (`still` na lista ou `--still`): grava um único JPG do instante `t` em `fontes/stills/`, já sem tarja. Anote o tempo de origem.

Um corte avulso, sem lista: `python3 cortes.py --um rosto trailer1965 95 --still`.

Retrato: rosto ocupando de 55 a 65% da janela, olhos a 38% do topo. Take de filme vale mais que foto de tapete vermelho.

## 3. Fotos e arquivos livres (`scripts/commons.py`)

- API do Commons: `generator=search` com `filetype:bitmap` no namespace 6, `prop=imageinfo` com `url|size|sha1|mime|extmetadata` e `iiurlwidth=1920`.
- Filtro de licença: CC BY, CC BY-SA, CC0 ou domínio público. Lado menor de 700 px ou mais, JPEG ou PNG. Acima de 1920 px de largura, baixa a miniatura de 1920.
- O primeiro candidato bom é baixado; os outros ficam em `outros` no índice para troca rápida.
- Troca manual: `python3 commons.py --dir fontes/commons --troca chave "File:Nome exato.jpg"`.
- Alvos em CSV (`chave,consulta`) ou JSON (`{"chave": "consulta"}`). A consulta em inglês costuma render mais.
- **User-Agent honesto** que identifica a ferramenta e um contato (defina `DOSSIER_CONTATO` com a URL ou o e-mail do seu projeto). Cliente genérico leva 429. Espere de 2 a 3 s entre arquivos e confira o `sha1`.
- O autor do crédito é o autor do arquivo no Commons, não o dono da obra fotografada.

## 4. HQs

- Caminho que funciona: matéria que reproduz a página, ou o arquivo de capa da Wikipedia em inglês. Anote obra, número, ano, roteiro, arte e de onde veio.
- Confira o capista na fonte: pedido de memória erra variante de capa.
- Site que recusa (403) não recebe nova tentativa.

## 5. Documentos e matérias

- Salve o HTML e um PNG da página em `documentos/`. A manchete na tela é lida palavra por palavra do arquivo salvo, com veículo e data.
- Recusa (robots, 401, 403, 429, desafio) é final. Não use modo furtivo nem User-Agent de navegador.
- Extração feita por modelo ajuda a achar o campo numa página longa, mas o texto que vai para a tela sai do HTML salvo.

## 6. Trava: folha de quadros de todo corte (`scripts/cortes.py --folha`)

Os erros que mais custaram em vídeos seguintes ao Bond: pessoa errada, época errada, quadro preto, cartela em inglês e descrição feita de memória. A trava é olhar os quadros antes do render.

1. Para cada corte usado, extraia de 2 a 4 qps (4 até 2,5 s, 3 até 6 s, 2 acima), já com o recorte, em 256 px de largura, numa grade de 6 colunas com o tempo da fonte em cada quadro.
2. Olhe a folha, não a descrição, e registre no índice, em `cortes_conferidos[]`:
   - `pessoas`: quem aparece, ou "nenhuma", ou "não identificável";
   - `epoca`: ano e obra da fonte;
   - `escuro`: intervalos com brilho médio abaixo de 20/255 (o script já calcula);
   - `texto_no_quadro`: cartela, título, legenda queimada ou logo, com a língua;
   - `descricao`: o que o plano mostra, tirado dos quadros;
   - `conferencia`: "bate com a cena" ou o que não bate.
3. Corte que não bate vai para um relatório com o bloco e o tempo da cena. Corte sem folha não entra.

Onde olhar: primeiro e último quadro (plano vizinho), cartela de créditos preta no fim do trailer, nome de pessoa na tela contra o rosto do corte, ano da régua contra o ano da fonte (3 anos ou mais de diferença vai para o relatório).

## Registro (`indice.json`)

Vídeo:

```json
{
  "origem": "YouTube, yt-dlp --js-runtimes node",
  "pagina": "https://www.youtube.com/watch?v=...",
  "canal": "...", "canal_id": "UC...", "canal_verificado": true,
  "titulo": "...", "data_envio": "AAAAMMDD", "largura": 1920, "altura": 1080, "duracao_s": 150,
  "licenca": "Material protegido. Trecho curto como citação e comentário, com crédito na tela.",
  "sha1": "...", "baixado_em": "AAAA-MM-DD",
  "credito_na_tela": "Cena: <título> © <estúdio>, <ano>",
  "cortes_conferidos": []
}
```

Foto do Commons:

```json
{
  "arquivo": "chave.jpg", "titulo_commons": "...", "pagina": "https://commons.wikimedia.org/wiki/File:...",
  "largura": 1920, "altura": 1280, "licenca": "CC BY-SA 4.0", "url_licenca": "...",
  "autor": "...", "data": "...", "descricao": "...", "sha1": "...", "baixado_em": "AAAA-MM-DD",
  "outros": ["File:Alternativa 1.jpg"]
}
```

## Créditos na tela

| Tipo | Formato |
|---|---|
| Cena ou trailer | `Cena: <título> © <estúdio>, <ano>` |
| Evento | `Imagens: <estúdio> em <evento>, <data> © <estúdio>` |
| Foto livre | `Foto: <autor>, <licença>` |
| Página de HQ | `Quadro: <HQ> <nº> (<ano>), <artista> · © <editora>` |
| Matéria | `<Veículo>, <data>` |

O crédito fica na barra inferior da moldura enquanto a peça está na tela.

## Entrega: `ACERVO_vN.md`

1. Tabela: bloco, o que a fala diz, arquivo, trecho (início e fim), resolução, dublado e crédito.
2. O que faltou: bloco, peça procurada, onde procurou e por que não achou.
3. Avisos: trecho abaixo de 720p, take menor que a cena, fala estrangeira sem legenda, arquivo repetido em dois blocos.

## Não fazer

- Baixar filme ou episódio inteiro.
- Baixar de canal pirata ou reupload quando existe o oficial.
- Esticar take curto para cobrir uma cena longa: a imagem trava. Entra mais filme ou outra peça.
- Repetir o mesmo arquivo em vários blocos sem avisar.
- Exibir material vazado, foto de vítima ou de menor.
