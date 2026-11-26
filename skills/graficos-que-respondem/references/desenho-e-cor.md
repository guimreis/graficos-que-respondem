# Desenho e cor

Cada regra tem um motivo. Quem for mexer no desenho precisa saber qual regra está quebrando.

| Regra | Como aparece nas formas |
|---|---|---|
| todo gráfico responde uma pergunta escrita | todo bloco abre com a pergunta, acima da manchete |
| o título afirma a conclusão | "A carteira cresceu 18 em 9 meses", no lugar de "Cascata da carteira" |
| a escala é uma promessa | eixo do zero, sempre, e altura proporcional ao dado |
| uma cor só para o que a mensagem defende | o resto em cinza; a cor entra uma vez |
| vermelho e verde carregam julgamento | alerta só no que é ruim de fato, e com rótulo junto |
| o nome vai na ponta | nome escrito na barra ou na ponta da linha, sem legenda de canto |
| três marcas de eixo bastam | o eixo tem três, e não cinco |
| sem régua não há leitura | linha tracejada da meta, da mediana ou do ponto de partida |
| anotação no ponto da dúvida, com parcimônia | uma só por desenho |
| a ordem das categorias é informação | ranking por tamanho; etapa na ordem do processo |
| tabela ganha quando a tarefa é conferir | o número exato sai em tabela |
| o denominador na ponta da língua | todo número com o seu total, na manchete |

## Oito categorias, no máximo

Acima de oito barras o olho perde o ranking e a página parece lista telefônica. Quando o dado
tem mais categorias, agrupe no vocabulário (regiões em macrorregiões, produtos em linhas) ou
corte no top 5 com a barra de Outros. O corte só vale se o tamanho do que ficou de fora
aparecer: se a barra de Outros passar da primeira, o corte esconde o assunto.

## A cor é do cliente, e julga

A moldura e o cinza são neutros, e a tipografia é a da marca (ou a do sistema). A cor viva
vem da marca de quem recebe o material, buscada na fonte (o tema do site, o CSS da org, o brandbook dele), e não estimada.
Toda marca tem duas cores:

| Papel | Onde entra |
|---|---|
| primária | o que vai bem, o destaque que a manchete nomeia, a parte que puxa para o lado bom |
| secundária | o alerta: o que piorou, o que passou do teto, o que a manchete condena |
| cinza | contexto, o resto |

A cor **julga**, e não decora. Na mesma página ela vale igual em todas as formas: saída boa
na primária, entrada que faz o saldo crescer na secundária, e o resto em cinza. Quem está do
lado bom do saldo fica em cinza, senão a página inteira grita e nada se destaca.

A cor da marca **nunca aparece desbotada**. Transparência só no cinza de contexto, para
pontos empilhados não virarem bloco. As exceções são o mapa de calor, onde a opacidade é a
quantidade, e a lavagem sob uma linha que continua cheia.

Em `pulso.paleta`: `AMBAR` é a primária (o destaque), `ALERTA` a secundária, `AZ` a primária
clara (segunda série), `INK` o preto do texto, `MUTE` o cinza de contexto, `TXT` o cinza dos
rótulos discretos, `GRADE` a linha de grade.

## O destaque é a resposta

Olhe o gráfico e ache o dado em destaque: ele é a resposta, e a manchete o nomeia.

- A manchete responde a pergunta inteira. "A venda cobriu todas as regiões ou ficou
  concentrada?" pede as duas metades.
- O rótulo da barra usa o termo da manchete. Se a resposta fala em desconto, a barra não diz
  abatimento.
- Empate divide o destaque quando o destaque é o líder. Quando a cor marca uma categoria
  escolhida por nome, o empate não conta.
- Sem tautologia: "à frente do segundo colocado" diz o que o ranking já diz.

## A parte hachurada

Hachura de 45 graus separa o que foi **cedido** do que foi **realizado**, sem competir com o
sólido. Ela vive dentro do bloco a que pertence (a margem cedida dentro do bloco da margem,
o cedido até a meta dentro da barra de desempenho), e tem piso de 6 pixels: sem ele, a parte
pequena some justo no caso que alguém pediu para enxergar. O padrão vai dentro do próprio
SVG, para o desenho continuar autocontido.

## Nenhum dado sai do desenho calado

Eixo cortado esconde caso. O extremo que esticaria o eixo e achataria o resto sai do eixo
pela regra de Tukey (Q3 mais 1,5 vezes o intervalo entre quartis), e fica escrito na nota,
com quantos e de quanto a quanto. Mediana e P90 saem de todos os casos, inclusive os
extremos: quem sai é o eixo, e não o dado.

## Os dois textos, e os vícios de cada um

| Errada | Certa | O vício |
|---|---|---|
| Quantos pedidos há em cada faixa de desconto? | Qual faixa de desconto leva a maior parte da margem? | mecânica |
| Onde o dinheiro escorre? | Qual linha da DRE mais pesa no resultado? | figura de linguagem |
| Qual região se destaca? | Onde precisamos colocar vendedor agora? | manda o leitor procurar |
| A curva de receita e a de custo têm a mesma inclinação? | O custo cresce mais rápido que a receita? | fala do desenho |
| Quantos clientes caem em cada quadrante? | Quais clientes pagam bem e custam pouco para atender? | fala do desenho |

O teste da pergunta: se a frase funcionaria sem trocar uma palavra num relatório de outro
cliente, ela está genérica demais. Pergunta de sim ou não serve à decisão
binária; quando o que decide é **onde**, a pergunta pede o lugar e a resposta é o nome dele.

A manchete é dinâmica: o gráfico fica, e o título muda com o dado. Quem monta o bloco
escreve a manchete, porque sabe o que o número quer dizer; regra não escreve português.

## Tom

Pergunta e manchete em frase direta, sem gíria e sem figura de linguagem fora da família da
marca (construção e segurança). Concordância também é conferência: "item" é masculino, e com
um item só o verbo vai para o singular.

Número em português: `formas.br(1234.5, 1)` dá `1.234,5`. Preço vai em duas casas; leitura de
fator ou coeficiente, em quatro.
