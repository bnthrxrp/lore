# Portão: leitura fria antes da voz

Dois portões, os dois antes de pagar a voz: um julga a história, o outro julga se o título promete o que o texto entrega. Um roteiro pode passar em um e falhar no outro.

Por que antes da voz: com a voz gravada o corpo fica travado, e a revisão só consegue mexer no gancho. Por que leitura fria: quando autor e revisor usam o mesmo manual, validam os mesmos erros. Por que frases em vez de nota: a nota de um leitor para um roteiro isolado quase não acompanhou a retenção real (correlação de 0,26 em oito vídeos).

## 1. Como roda

| Item | Regra |
|---|---|
| Quem aplica | Um leitor que não escreveu o texto e não viu a conversa: um subagente novo, de preferência em outro modelo. Sem subagente, faça uma passada separada e escreva "revisão própria, não independente" |
| O que recebe | Só a fala e os títulos, mais este arquivo. Não recebe `historia.md`, a página de tese nem o dossiê |
| O que devolve | Uma tabela com veredito por critério, a frase citada e a posição em % das palavras |
| Quando | Depois da checagem de fato, antes da voz |
| Quantas voltas | Duas. A segunda reprovação pelo mesmo critério devolve o trabalho à página de tese |
| O que não faz | Não reescreve, não dá nota de 0 a 10, não confere tempo de voz |

A posição se mede em porcentagem das palavras. `python3 scripts/fala.py roteiro.md --chave "termo|outro termo"` dá as palavras por bloco, a frase que cai em 1:00 e em cada terço, onde a chave aparece e parte das contagens da seção 3 (A2, A3 e A6). Use na chave termos que só a tese tem; palavra comum ("acordo", "mudança") traz frase que não é volta. A1, A4, A7 e A8 são de leitura. Não conte posição de cabeça.

## 2. Portão narrativo: quatro critérios que bloqueiam

| # | Critério | Como conferir | Passa | Reprova |
|---|---|---|---|---|
| G1 | Chave de leitura antes de 1:00 | Copie a frase que dá ao espectador algo para testar nos blocos seguintes: uma regra (tese) ou um objeto ou contagem que vai voltar (régua). Troque o nome da franquia por outro | A frase existe, está nas primeiras 160 palavras (ou dentro do primeiro bloco, se ele tiver até 250), e fica falsa com outra franquia | Não há frase; a frase serve para qualquer franquia; a chave só aparece no fecho |
| G2 | A chave volta no miolo | Marque onde a chave reaparece entre 30% e 70% das palavras | Duas voltas ou mais, cada uma com um fato novo, fala ou decisão de alguém | Nenhuma volta, ou volta que só repete a mesma alegação |
| G3 | Pergunta aberta em cada terço | Aos 33%, aos 50% e aos 67% das palavras, cite a pergunta que está aberta e a frase que a abriu | Há pergunta citável nos três pontos. Se a pergunta do título já foi respondida, existe uma segunda | Algum ponto sem pergunta. Pergunta do título respondida antes da metade sem sucessora. Promessa principal só paga depois de 80%, sem pagamento no meio |
| G4 | Primeiro bloco em uma linha | Escreva a pergunta do bloco em uma linha. Depois diga, frase por frase, se ela serve a essa pergunta | Toda frase serve à mesma pergunta: é o fato que a abre, uma prova dela, a chave, ou o laço para o bloco seguinte | Há frases que abrem uma segunda frente, sem ligação com a primeira; ordem ao espectador no lugar de fato |

| Resultado | Condição | O que acontece |
|---|---|---|
| Aprovado | Os quatro passam | Segue para o portão de pacote |
| Devolvido com correção | Nenhum reprova; um ou dois ficam parciais; ou três avisos ou mais | Volta ao autor com a frase e o trecho a corrigir |
| Reprovado | Um ou mais reprovam | Volta ao autor. Se G1 reprova, volta à página de tese |

Casos de fronteira:

- **O que é chave.** É algo que o espectador consegue aplicar ao bloco seguinte: uma regra sobre como a franquia se comporta, ou um objeto ou contagem que volta. Um fato isolado ("Stallone diz que ficou sem participação na propriedade") e a própria pergunta do título não são chave. Sem chave, G1 reprova.
- **Teste da troca.** Vale para a ideia, e não para o nome próprio: a regra descreveria qualquer franquia longa? "Resistiu porque soube mudar" descreve todas.
- **Primeiro bloco.** É o primeiro bloco marcado pelo autor. Sem marcação, as primeiras 160 palavras.
- **Uma pergunta.** A pergunta em dois tempos ("como sobreviveu, e o que sobra agora?") conta como uma. A última frase do bloco, quando é o laço para o bloco seguinte, não conta como segunda pergunta. Três objetos que provam a mesma ideia são um assunto. O que reprova G4 é frente concorrente: no mesmo bloco, o calendário de dois filmes, um vilão, um filme cancelado e a disputa de autoria, cada um pedindo uma resposta diferente.
- **Ordem ao espectador.** Frase no imperativo dizendo o que ele deve fazer antes ou durante o vídeo ("Antes de dar o play, você precisa"). "Você reconhece essa escadaria" é convite e não reprova G4; entra em A5 se repetir a forma dos vídeos anteriores.
- **Volta.** Conta-se por bloco. Três frases seguidas com a chave no mesmo bloco são uma volta.
- **Pergunta aberta.** Tem ligação com o título ou com a chave, e ainda está sem resposta no marco. A pergunta do título vale enquanto não foi respondida; um caso que a confirma em parte não a fecha. Pergunta aberta e fechada no mesmo bloco não conta. A sucessora precisa estar aberta no marco seguinte. Se a pergunta segue aberta pela letra e nenhum bloco perto do marco trata dela, marque parcial e cite o último bloco que tratou.
- **Parcial.** O critério é cumprido pela letra, com uma ressalva que o leitor cita: a chave existe e aparece em 1:10; há duas voltas e uma só repete; a pergunta do terço existe e é fraca. Na dúvida entre parcial e reprova, cite a frase e marque parcial.
- **Reprova e avisos juntos.** Vale o mais grave: reprovado.
- **Promessa.** O que o título e o primeiro bloco dizem que o vídeo vai mostrar. Na tabela de promessas, escreva "paga em parte" ou "não paga" quando for o caso.

## 3. Avisos: entram no relatório e não bloqueiam sozinhos

| # | Sinal | Como medir | Limite |
|---|---|---|---|
| A1 | Blocos soltos | Para cada bloco: ele prova a chave, ou move uma pergunta aberta do título ou do primeiro bloco? Conte os que não fazem nem uma coisa nem outra | Mais de um terço dos blocos, ou três seguidos |
| A2 | Atribuição de veículo na fala | `scripts/fala.py`, por mil palavras | Acima de 5 |
| A3 | Alegação central repetida com as mesmas palavras | `scripts/fala.py` lista os trechos repetidos | Mais de duas vezes |
| A4 | Ponte que só anuncia o assunto seguinte ou comenta o bloco | Leia a última frase de cada bloco | Mais da metade dos blocos |
| A5 | Fórmula de abertura | Compare a primeira frase com as dos dois vídeos anteriores | Mesma construção |
| A6 | Frase de pesquisa na fala | "produção reportada em cerca de", "entram nesta ficha quando", "nas fontes" | Qualquer ocorrência |
| A7 | Fecho sem resposta | A última parte responde a pergunta do título com fato? | Não responde, ou admite que não há resposta |
| A8 | Contradição da chave | Algum bloco desmente a tese sem que a fala reconheça | Qualquer ocorrência |

Como contar:

- A1 usa a chave como foi citada em G1, sem alargar. Bloco que paga uma promessa do primeiro bloco não é solto.
- A2: o número do medidor é o piso. Ele só conhece uma lista de veículos; o leitor acrescenta os que faltam e vale a contagem do leitor. Veículo é imprensa: jornal, revista, site, agregador de crítica ou de bilheteria. Órgão público, premiação e a empresa que faz parte da história não contam.
- A3 conta a mesma alegação sem fato novo, também quando as palavras mudam. O medidor só pega a repetição literal. Trecho repetido que é fórmula de pesquisa ("com produção reportada em cerca de") vai para A6, e não para A3. A recapitulação do fecho não conta como repetição. Fala nova da mesma pessoa, em outro momento da história, é fato novo.
- A4 não inclui o fecho. Pergunta que nomeia o objeto da resposta ("como aquele filme criou os três símbolos?") é ponte boa. Frase que traz um fato ou uma consequência também. Só conta a que se limita a dizer que algo vem aí ("E abriu outro território.") ou a comentar o que passou.
- A8 conta o caso que o próprio texto narra e que contraria a chave sem que a fala reconheça. Não conta o que o leitor deduz de fora do texto.
- A6 é a frase em que o narrador fala da pesquisa, e não do fato: como o número foi obtido, o que ainda não foi publicado, o que as fontes permitem dizer.
- Aviso que não dispara entra na tabela como "não dispara", com a medida.

Eles não bloqueiam porque nenhum tem efeito medido sozinho. Dois dos vídeos de melhor retenção têm contagem alta em A2, e a forma da ponte não mostrou efeito consistente. Três avisos ou mais devolvem o roteiro com correção.

É o leitor quem registra onde cada promessa do título e do gancho é paga, com bloco e posição. O autor não preenche tabela de promessas: tabela preenchida pelo autor registra a intenção dele.

## 4. Portão de pacote: cinco critérios, um por título

Cada célula sai como passa, parcial, reprova ou sem material.

| # | Critério | Como conferir | Reprova |
|---|---|---|---|
| K1 | O título é verdadeiro no dia da publicação | Confira cada afirmação do título contra o dossiê, com data | Afirma algo que ainda não ocorreu ou que o vídeo não traz |
| K2 | A pergunta do título está dita no primeiro bloco | Cite a frase | A pergunta falada no primeiro bloco é outra |
| K3 | A pergunta do título é respondida com fato | Cite o bloco e a frase | Resposta genérica, ausente, ou admissão de que não há resposta |
| K4 | O título existia antes da escrita | Confira a página de tese e pacote | Título criado ou trocado depois do texto |
| K5 | Um espectador de 55 anos que não é fã entende o título | Liste os nomes e termos que o título pressupõe | Nome de personagem secundário, sigla, apelido de bastidor, jargão do canal |

Avança com dois títulos e duas capas aprovados para o teste A/B. Para este portão o leitor recebe também a página de tese e o dossiê.

- K2: "como" no título e "por que" na fala são a mesma pergunta quando a mesma resposta serve às duas.
- K5: para cada nome ou termo do título, a pessoa de fora saberia dizer quem ou o que é? Nome do filme ou do protagonista que foi sucesso de massa passa. Termo jurídico, financeiro ou de bastidor não passa.

Este portão mede se a promessa é honesta e sustentada. Ele não mede se o título atrai clique. No teste retroativo, só o Bond passou nos cinco, mas os outros sete tiveram resultados de clique muito diferentes entre si. Atração só se mede com o teste A/B.

## 5. Leitura pareada

O leitor recebe o primeiro bloco e dois blocos do miolo do roteiro novo ao lado de um trecho-âncora, sem saber qual é qual, e responde qual dos dois continuaria assistindo, citando a frase que decidiu. O resultado fica registrado e não bloqueia. Comparar é o que um leitor faz melhor que pontuar.

Âncoras: o primeiro bloco do Bond (em `historia.md`, seção 5) e os dois pagamentos da tese (seção 7). Acrescente os melhores trechos do próprio canal conforme eles aparecerem.

## 6. Formato (confere por busca, bloqueia)

- Sem travessão, meia-risca nem reticências na fala.
- Citação em língua estrangeira traduzida.
- Nada de "segundo a Wikipedia", "nas fontes consultadas", "neste vídeo".
- Opinião marcada ("na minha visão"); rumor marcado como rumor.
- Decimais, siglas e símbolos escritos como devem ser falados.

## 7. Entrega

```
# <código ou nome do arquivo> · roteiro vN · APROVADO | DEVOLVIDO COM CORREÇÃO | REPROVADO (data)

## Portão narrativo
| # | Critério | Veredito | Frase citada | Posição (% das palavras) |

## Avisos
| # | Sinal | Medida | Blocos |

## Onde cada promessa é paga
| Promessa (título, gancho) | Bloco | Posição | Frase |

## Portão de pacote
| Título | K1 | K2 | K3 | K4 | K5 |

## O que está forte
(no máximo 3 linhas, para o autor não mexer no que funciona)
```

## 8. Como o portão se saiu nos oito roteiros

| Roteiro | Narrativo | Motivo | Retenção |
|---|---|---|---|
| Vingadores | Aprovado | Régua das "apostas" volta quatro vezes entre 35% e 68% | 1ª |
| Homem-Aranha | Devolvido | Chave presente no início e no fim, rala no miolo | 2ª |
| Harry Potter | Reprovado em G3 e G4 | Tese boa aos 2%, não volta entre 4% e 97% | 3ª |
| Bond | Aprovado | Tese antes de 1:00, paga duas vezes com fala | 4ª |
| Star Wars, Batman, GTA, Rocky | Reprovados | Sem chave no início, ou alegação repetida | 5ª a 8ª |

Teste com leitor frio em 09/12/2026 (subagente em outro modelo, recebendo só a fala e este arquivo):

| Roteiro | Veredito do leitor | O que pegou |
|---|---|---|
| Rocky | Reprovado em G3 | Pergunta do título respondida aos 14%; nenhuma pergunta aberta de 55% a 93%; 13 de 20 blocos soltos |
| Batman | Reprovado em G2 e G4 | Quatro frentes no primeiro bloco; a chave só volta aos 99% |
| Bond | Devolvido com correção | Nenhum critério reprova. G4 parcial (improviso e pêndulo no mesmo bloco) e aviso A8: a mudança depois da queda de bilheteria da era Dalton contraria a tese e a fala não reconhece |

A primeira rodada reprovou o Bond em G4, porque o leitor contou o laço final do bloco como segunda pergunta. Os casos de fronteira da seção 2 nasceram dessa rodada. O limite de A4 também saiu dela: com um quarto, o aviso disparava nos três roteiros (40%, 59% e 84% das pontes), sem separar nada; com metade, separa o Bond dos outros dois. É calibragem em três textos.

Sete de oito ficam coerentes com a retenção. O Harry Potter é a exceção: é reprovado e retém bem. Os critérios foram escritos depois de ver os dados desses mesmos oito, então o teste de verdade são os vídeos seguintes. Trate o portão como a melhor régua disponível, e registre em `leituras.md` cada vez que ele errar.
