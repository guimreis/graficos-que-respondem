# Os módulos, para copiar ou importar

Tudo mora no pacote `scripts/pulso/`. Outra skill do plugin importa pelo caminho relativo,
porque as skills são instaladas juntas:

```python
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..',
                                'graficos-que-respondem', 'scripts'))
from pulso import paleta, formas, pagina, marca, deck, saida, conferir
```

Quem precisa rodar fora do plugin copia a pasta `pulso/`; a marca (opcional) vem de
`GRAFICOS_MARCA`, de `./marca/` ou de `marca/` ao lado de `scripts/`.

Dependências: Python 3.9 ou mais novo, Pillow (logo e símbolo), Google Chrome (PDF e
fotos; caminho em `GRAFICOS_CHROME`), poppler (`pdfunite`, `pdfinfo`, `pdftoppm`) e
`python-pptx` (PPTX).

## `pulso.paleta`: cor, largura e ajudantes

| Nome | O que é |
|---|---|
| `definir_marca(primaria, secundaria, primaria_clara=None)` | a cor do cliente; reescreve também os módulos `pulso.*` já carregados. Também aceita `GRAFICOS_CORES="#p,#s"` no ambiente |
| `marca()` | (primária, secundária, primária clara) em uso |
| `INK`, `MUTE`, `TXT`, `GRADE` | preto do texto, cinza de contexto, cinza de rótulo, linha de grade |
| `AMBAR`, `ALERTA`, `AZ`, `VERDE` | destaque (primária), alerta (secundária), segunda série, lado bom |
| `MEIA`, `CHEIA`, `TERCO` | 468, 980 e 313: as larguras em que o desenho nasce |
| `esc(t)` | escape de HTML |
| `eixo_y(p, esq, dir_, cima, h, topo, marcas=3)`, `cabe(x, texto, ja, fs)`, `passo_rotulo(n, larg)` | ajudantes para escrever forma nova no mesmo padrão |

## `pulso.formas`: as formas em SVG

Toda função recebe o dado contado e a largura, e devolve o SVG como texto (`histograma`
devolve também a contagem a partir do corte e o total). Texto de assunto entra por `textos`
ou por parâmetro nomeado; o padrão é neutro.

| Função | Dado que recebe |
|---|---|
| `kpis(cartoes, larg=CHEIA, cols=None)` | `[{'rotulo', 'valor', 'regua', 'unidade'?, 'cor'?}]`; `cols` quebra em linhas |
| `cascata(inicio, entrou, saiu, rotulos, unidade, larg=CHEIA, textos=None)` | saldo inicial, listas de entrada e saída por período |
| `ponte(passos, larg=CHEIA, destaque=None, formato=None)` | `[(rótulo, valor, 'total'|'mais'|'menos')]`; total que não fecha levanta erro |
| `composicao(partes, larg=CHEIA, destaque=None, formato=None, total_rot)` | `[{'nome', 'valor', 'hachura'?, 'cor'?}]` na ordem do raciocínio |
| `desempenho(realizado, cedido=0, meta=100, larg=MEIA, unidade='%', ...)` | realizado e cedido na unidade da meta |
| `barras_deitadas(itens, larg=MEIA, destaque=None, cor_destaque=None)` | `[(nome, valor)]`; destaque por índice, nome ou lista |
| `top_mais_outros(itens, larg=MEIA, n=5, unidade)` | `[(nome, valor)]` |
| `curvas(acum_ent, acum_sai, rotulos, larg=MEIA, textos=None)` | duas séries acumuladas |
| `multiplos(series, larg=MEIA, destaque=None)` | `{nome: [valores]}` |
| `indice(series, rotulos, larg=MEIA, destaque=None, unidade='', textos=None)` | `{nome: [valores]}` com base maior que zero |
| `inclinacao(itens, rot_antes, rot_depois, larg=MEIA, unidade='')` | `[(nome, antes, depois)]` |
| `area_empilhada(series, rotulos, cores, larg=MEIA, anotar_pico=True, aria)` | `{nome: [valores]}` |
| `linha_taxa(taxas, rotulos, larg=MEIA, meta=100, rot_meta)` | taxa por período, `None` no período sem taxa |
| `histograma(valores, mediana, p90, larg=MEIA, faixas=None, corte=3, textos=None)` | valores, e as faixas `[(de, até, rótulo)]` |
| `tira_pontos(valores, larg=MEIA, unidade='dias', rotulo, posicao)` | valores |
| `quartis(linhas, larg=MEIA, unidade='dias')` | `[(grupo, [valores])]` |
| `fora_da_faixa(valores, k=1.5)` | devolve (corpo, extremos, corte) pela regra de Tukey |
| `dispersao(pontos, mediana, rotulos_x, larg=MEIA, textos=None)` | `[(índice do período, valor)]` |
| `dispersao_xy(pontos, rotx, roty, larg=MEIA, nota='', rot_alvo)` | `[(x, y)]` |
| `matriz_quadrantes(pontos, rotx, roty, nomes, larg=MEIA, alvo=0, nota='', corte=None, agrupar=False)` | `[(x, y)]` e os quatro nomes; `corte=(x, y)` põe vários recortes nos mesmos quadrantes; `agrupar` junta os pontos iguais num círculo com a contagem |
| `bolhas(pontos, larg=MEIA, rotx, roty, rott)` | `[(x, y, tamanho, rótulo)]` |
| `empilhada100(grupos, categorias, cores, larg=MEIA, total_rot)` | `[(grupo, [valores por categoria])]` |
| `empilhada_unica(itens, cores, larg=MEIA)` | `[(nome, valor)]` |
| `divergente(itens, referencia, larg=MEIA, unidade, rot_ref)` | `[(nome, valor)]` e a referência |
| `pontos_eixo(itens, larg=MEIA, unidade, referencia, rot_ref)` | `[(nome, valor)]` |
| `mapa_calor(linhas, colunas, matriz, larg=MEIA)` | nomes e a matriz de contagens |
| `colunas(itens, larg=MEIA, unidade='')` | `[(nome, valor)]` em ordem natural |
| `progresso(itens, larg=CHEIA, alvo=100, textos=None)` | `[(nome, concluídas, total)]` |
| `treemap(itens, larg=MEIA, alt=250, destaque=None)` | `[(nome, valor)]`, muitas categorias |
| `pizzas(perspectivas, larg=CHEIA, cols=3)` | `[{'titulo', 'itens', 'destaque'?}]`, poucas fatias |
| `pizza_contra_barra`, `eixo_cortado`, `espaguete_contra_paineis`, `radar_contra_barras`, `alfabetica_contra_ordenada` | antiexemplos, só para aula e galeria |
| `br(v, casas=0)` | número no formato brasileiro |

## `pulso.pagina`: o HTML autocontido

| Função | O que devolve |
|---|---|
| `documento(titulo, blocos, rodape='', cabecalho='', css_extra='')` | a página inteira, tema claro e escuro, SVG acompanhando o tema |
| `secao(pergunta, manchete, desenho, fonte, larga=False)` | um bloco; a nota de leitura do SVG sai como `p.comoler` |
| `titulo_secao(titulo, sub, n, abre=False)` | o separador entre grupos de blocos |
| `linha_fonte(origem, recorte, quando, fuso='UTC')` | "Fonte: origem · recorte · medido em dd/mm/aaaa hh:mm UTC" |
| `cabeca(titulo)`, `tema(ink, txt)`, `css_painel()`, `CSS_SVG_TEMA` | as peças, para quem monta o próprio layout |

## `pulso.marca`: logo, B outline, fonte

`embutir(nome, mime=None)`, `logo_branco()`, `logo_preto(altura=60)`,
`b_outline(altura=None, cor=None)`, `asterisco(cor, tam)`, `fontes()`, `caminho(nome)`, e as
constantes `ASSETS`, `CASA`, `SITE`.

## `pulso.deck`: o deck 1920x1080

| Função | O que devolve |
|---|---|
| `capa(rotulo, titulo, sub, pe, direita, foto)` | a capa preta com foto, logo e casa |
| `slide(bloco, perg, manchete, desenho, fonte, pag, ler='', traduzir=None, glossario=None)` | um gráfico por slide, com nota adesiva na primeira vez |
| `slides_tabela(tabela, pag, por_slide=5, teto=15, titulo, rotulo, apoio, sobra, fonte)` | (lista de slides, última página) |
| `divisor(titulo, sub, n)`, `fecho(pe, titulo, sub, link, direita, rotulo)` | separador e encerramento |
| `render(titulo, slides)` | o HTML do deck, com a fonte embutida |
| `partes(secao_html)` | (pergunta, manchete, desenho, fonte, como ler) de um bloco de `pagina.secao` |
| `cabecalho`, `rodape`, `nota_adesiva`, `alfinete`, `tirar_leitura`, `frases`, `afirmar`, `nota_de` | as peças do slide |

## `pulso.saida`: PDF e PPTX

`para_pdf(html, pdf, por_lote=10, palco='deck-stage')` (deck, em lotes, com a contagem
conferida), `pagina_para_pdf(html, pdf)` (página única pelo `@page` dela),
`para_pptx(pdf, pptx, dpi=110)` (devolve o caminho e o número de slides), `paginas(pdf)` e
`chrome(*args)`.

## `pulso.conferir`: as conferências

`conferir(html, larg=980)` roda as oito do HTML; `fotografar(caminho, pasta, larguras)` tira as
fotos e mede; `rolagem_lateral(medidas)` e `texto_contra_grafico(medidas)` julgam as medidas;
`main(argv)` é a linha de comando. Cada conferência também existe solta (`geometria`,
`legibilidade`, `sobreposicao`, `texto_cortado` e as demais).
