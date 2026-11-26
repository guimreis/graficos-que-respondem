# As conferências

`scripts/pulso/conferir.py`. Cada uma nasceu de um defeito que só o olho do operador pegou,
e existe para ele não voltar.

```bash
python3 -m pulso.conferir pagina.html                  # as oito do HTML
python3 -m pulso.conferir pagina.html --largura 980    # largura da coluna cheia, se mudou
python3 -m pulso.conferir pagina.html --fotos fotos/   # e as três no navegador
```

Sai com 1 se qualquer uma achar algo. Em código: `conferir.conferir(html)` devolve a lista
`(nome, achados, o que reprova)`; `conferir.fotografar(caminho, pasta)` devolve as fotos e as
medidas.

## As oito do HTML

| Conferência | O que reprova | De onde veio |
|---|---|---|
| geometria | elemento desenhado fora da moldura do SVG | rótulo do P90 em x=29003 numa tela de 468 |
| bloco vazio | seção sem desenho nenhum | um funil portado sem o CSS, que saiu como número solto |
| legibilidade | texto que, DEPOIS da escala, fica abaixo de 9px | treemap nascido em 468 e mostrado em 313 |
| manchete | manchete que descreve a forma, sem concluir nada | "uma barra só, e o total escrito embaixo" |
| denominador | total repetido dentro do desenho quando já está na manchete | "162 no total" três vezes na mesma tela |
| pergunta | pergunta sobre o desenho, ou contagem mecânica | "a curva acumulada tem a mesma inclinação?" |
| sobreposição | dois textos no mesmo pedaço da tela | rótulo de ponta em cima do rótulo vizinho |
| texto cortado | texto cuja largura passa da borda do desenho | legenda que começava em 414 numa tela de 468 |

A de legibilidade mede o que o olho vê: o tamanho na tela é o declarado vezes a escala do
SVG, e a escala sai da largura real da coluna em que ele cai. Desenhar largo e mostrar
estreito encolhe o texto sem que nada saia do lugar, e por isso as outras passavam.

A largura do texto é estimada em 0,55 do tamanho da fonte por caractere (0,62 em negrito),
que é a média de uma grotesca. A estimativa erra para mais, que é o lado certo: ela avisa
antes de encostar.

## As três no navegador

| Conferência | O que faz |
|---|---|
| fotos | a página inteira em PNG, em 1440 e em 390 px, para ler com os olhos |
| rolagem lateral | reprova a largura em que a página rola para o lado |
| texto contra gráfico | reprova o bloco em que pergunta, manchete e fonte somam mais área que o desenho |

**A janela do Chrome headless não desce de 500 px.** Com `--window-size=390` o layout
acontecia em 500 e a foto saía cortada, escondendo justamente a rolagem lateral do celular.
Por isso a página é medida e fotografada dentro de um iframe da largura exata.

**O texto não pode ganhar do gráfico.** Entrega visual é gráfico e número grande. A regra
pega, no celular, os quatro cartões numa linha só (letra miúda, manchete enorme) e a barra
baixa demais para a manchete que carrega. O conserto é na forma (`kpis(..., cols=2)`, barra
mais alta), e nunca afrouxar a régua.

As fotos existem para ser abertas: a medida não vê tudo. Leia a de 390 com atenção.
