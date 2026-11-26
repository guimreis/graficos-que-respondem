# Perguntas e formas

O método manda começar pela pergunta, e a forma sai dela. Cada forma abaixo está em `scripts/pulso/formas.py`, recebe o dado já contado
e a largura em que vai aparecer, e devolve o SVG.

## As perguntas genéricas, e a forma certa de cada uma

| Família | Pergunta | Forma | Função |
|---|---|---|---|
| indicadores | Como está a operação, em quatro números? | cartões, cada um com a régua ao lado | `kpis(cartoes, larg, cols)` |
| fluxo | O saldo cresceu ou diminuiu? | cascata de entrada e saída, com régua no nível de partida | `cascata(inicio, entrou, saiu, rotulos, unidade, larg, textos)` |
| fluxo de valor | Do total A ao total B, o que somou e o que subtraiu? | ponte de valor | `ponte(passos, larg, destaque, formato)` |
| parte do todo | De que o total é feito, na ordem do raciocínio? | barra única de 100%, com a parte cedida hachurada | `composicao(partes, larg, destaque, formato)` |
| contra a meta | A meta chegou, e quanto foi cedido? | barra contra a meta: sólido realizado, hachurado cedido | `desempenho(realizado, cedido, meta, larg)` |
| ranking | Quem lidera, e por quanto? | barras deitadas ordenadas, nome à esquerda, valor na ponta | `barras_deitadas(itens, larg, destaque)` |
| ranking com cauda | Quem são os cinco maiores, e quanto sobra? | top 5 mais Outros | `top_mais_outros(itens, larg, n)` |
| tempo | Entrada e saída andam no mesmo ritmo? | duas curvas acumuladas; o vão entre elas é o saldo | `curvas(acum_ent, acum_sai, rotulos, larg)` |
| tempo | Qual série ganha e qual perde terreno? | painéis pequenos, eixo comum, ordenados pelo valor de hoje | `multiplos(series, larg, destaque)` |
| tempo | Quem variou mais sobre o próprio tamanho? | índice base 100 | `indice(series, rotulos, larg, destaque, unidade)` |
| tempo | Antes e depois, por categoria? | inclinação | `inclinacao(itens, rot_antes, rot_depois, larg)` |
| tempo | Quanto no total, e de que esse total é feito, mês a mês? | área empilhada com o pico anotado | `area_empilhada(series, rotulos, cores, larg)` |
| tempo | Em que ritmo, e não em que volume? | linha de taxa com a linha do empate | `linha_taxa(taxas, rotulos, larg, meta)` |
| distribuição | Qual o caso típico e qual o pior? | histograma com mediana e P90 | `histograma(valores, mediana, p90, larg, faixas, corte)` |
| distribuição | Os valores se amontoam? | tira de pontos, com mediana e P90 | `tira_pontos(valores, larg, unidade, rotulo)` |
| distribuição | Cada grupo segura o caso por quanto tempo? | faixa de quartis por grupo | `quartis(linhas, larg, unidade)` |
| relação | Duas medidas andam juntas? | dispersão, um ponto por caso, com as duas medianas | `dispersao_xy(pontos, rotx, roty, larg)` |
| relação | O que atacar primeiro? | matriz de quadrantes nomeados | `matriz_quadrantes(pontos, rotx, roty, nomes, larg, alvo)` |
| relação | Três medidas de uma vez? | bolhas (posição e tamanho) | `bolhas(pontos, larg, rotx, roty, rott)` |
| comparação | A mistura muda de um grupo para outro? | barras de 100% empilhadas | `empilhada100(grupos, categorias, cores, larg)` |
| comparação | Quem passou da referência e quem ficou abaixo? | barra divergente | `divergente(itens, referencia, larg)` |
| comparação | Duas categorias cruzadas? | mapa de calor, número dentro da célula | `mapa_calor(linhas, colunas, matriz, larg)` |
| comparação | Categorias com ordem natural (dia da semana, mês)? | colunas em pé | `colunas(itens, larg, unidade)` |
| progresso | Qual frente está mais perto de concluir? | barra contra o alvo, com a pista do total | `progresso(itens, larg, alvo)` |
| conferência | Qual é o número exato? | tabela | HTML `<table>` |

## Exemplos por assunto

| Assunto | Pergunta de decisão | Forma |
|---|---|---|
| vendas | Onde precisamos colocar vendedor agora? | barras deitadas, a região líder na cor |
| vendas | A carteira de clientes está crescendo? | cascata: entraram e saíram por mês |
| preço | De cada R$ 100 de preço cheio, quanto chega à receita líquida? | ponte |
| preço | Para onde vai cada real do preço? | composição, margem na cor, parte cedida hachurada |
| margem | A margem planejada chegou ao pedido? | desempenho contra a meta |
| margem | O desconto alto é exceção ou rotina? | tira de pontos com mediana e P90 |
| margem | Desconto maior traz volume maior? | dispersão com as medianas |
| financeiro | Quando o caixa fica descoberto? | curvas acumuladas de entrada e saída |
| financeiro | Da receita bruta ao resultado, o que pesou mais? | ponte da DRE |
| operação | Os pedidos atrasados são novos ou antigos? | histograma de idade com corte |
| operação | Qual linha piorou mais desde o trimestre passado? | inclinação |
| CRM | Qual etapa do funil segura a oportunidade por mais tempo? | faixa de quartis por etapa |
| CRM | Quais oportunidades pagam bem e custam pouco? | matriz de quadrantes |

## Três escolhas que merecem o porquê

**Curvas acumuladas, no lugar de uma linha de saldo.** Duas linhas saindo do mesmo zero
mostram a entrada e a saída separadas. Uma linha de saldo mostraria só a diferença, e
esconderia se entrou muito e saiu muito, ou se nada se mexeu.

**Histograma, no lugar da média.** A média esconde a forma. A mediana responde o caso
típico, o P90 responde os piores casos, e as duas entram escritas. Mediana de 12 com P90 de
16 é outra história que mediana de 12 com P90 de 90.

**Dispersão sem reta.** Cada ponto é um caso real, e os que ficam bem acima da régua são os
que se perdem em qualquer média. A reta que atravessaria a nuvem seria lida como causa, e
por isso entra só a régua da mediana.

## Uma forma por dado

Numa mesma página, um dado tem uma forma só. Duas formas sobre o mesmo conjunto dividem a
atenção e obrigam o leitor a somar dois desenhos. Quando duas competem, fica a que o método
prefere para aquela pergunta: barra ordenada para ranking, cascata para entrada contra
saída, ponte para decomposição de valor, quartis para tempo por grupo.

## Os antiexemplos

O método ensina o erro mostrando-o ao lado da forma certa, e as funções existem para isso,
em galeria de escolha e em aula: `pizza_contra_barra`, `eixo_cortado`,
`espaguete_contra_paineis`, `radar_contra_barras`, `alfabetica_contra_ordenada`. Antiexemplo
não vai para material de cliente.

A pizza (`pizzas`) só é aceita com poucas fatias e uma claramente dominante. Acima de cinco
fatias, ou sem dominante, a forma certa é a barra ordenada.
