---
name: graficos-que-respondem
description: Método de gráfico para painel e relatório de QUALQUER dado (vendas, preço, margem, DRE, financeiro, operação, CRM), com visual neutro em preto e branco e a marca de quem recebe. Começa pela pergunta de negócio e só então escolhe a forma (cascata, ponte de valor, barras ordenadas, curvas acumuladas, histograma com mediana e P90, dispersão, painéis pequenos, tabela, cartões com régua, barra de composição com a parte cedida hachurada). Manchete com a conclusão e o número, e linha de fonte em todo gráfico. Entrega formas em SVG puro, HTML autocontido com tema claro e escuro, deck 1920x1080, PDF por Chrome headless, PPTX e conferências que fotografam a página em 1440 e 390. Use quando pedirem "gráfico", "painel", "dashboard", "relatório para o cliente", "deck", "visualizar dados", "PDF do relatório", "gráfico de margem", "cascata de preço", ou quando a tela tiver mais texto que gráfico.
allowed-tools: Bash(*) Read(*) Write(*)
---

# Gráficos: o método e a ferramenta, para qualquer dado

Painel bom mostra número grande, gráfico e manchete curta. Quem recebe é empresário,
e decide olhando. Página com mais texto que desenho está errada, qualquer que seja o assunto.

Esta skill guarda o método e a ferramenta. O dado chega pronto de quem chama (base de
pedidos, DRE, CRM, fila de trabalho), e daqui saem o painel, o deck, o PDF e o PPTX.

## A ordem de trabalho

1. **Escreva a pergunta de negócio** que o gráfico responde, antes de escolher a forma. A
   pergunta é a de quem decide, e tem resposta fechada: "Onde o desconto está fora da
   política?", e não "Quantos pedidos há em cada região?".
2. **Escolha a forma pela pergunta**, na tabela abaixo.
3. **Escreva a manchete com a conclusão e o número**, e confira que o desenho a sustenta:
   "No Nordeste: 44 dos 87 pedidos passam do teto de 8%" (fonte: o painel do `exemplo.py`).
4. **Ponha a cor só no que a manchete nomeia.** O resto fica em cinza.
5. **Escreva a linha de fonte**: de onde veio o dado, que recorte, e quando foi medido.
6. **Rode as conferências** e leia as fotos em 1440 e 390 antes de mostrar a alguém.

## A pergunta escolhe a forma

| Pergunta de negócio | Forma | Função |
|---|---|---|
| Como está a operação, em poucos números? | cartões, cada um com a régua ao lado | `kpis` |
| O saldo cresceu ou diminuiu, e por quê? (carteira, fila, estoque, caixa) | cascata de entrada e saída | `cascata` |
| Do preço cheio ao líquido, para onde foi o dinheiro? (DRE, preço, variação de margem) | ponte de valor | `ponte` |
| Para onde vai cada real do preço? | barra única de composição, com a parte cedida hachurada | `composicao` |
| A meta chegou? Quanto foi cedido? | barra contra a meta, realizado sólido e cedido hachurado | `desempenho` |
| Quem lidera, e por quanto? (região, vendedor, produto) | barras deitadas ordenadas | `barras_deitadas` |
| Entrada e saída andam no mesmo ritmo? | duas curvas acumuladas; o vão é o saldo | `curvas` |
| O caso típico e o pior caso? (prazo, desconto, ticket) | histograma com mediana e P90, ou tira de pontos | `histograma`, `tira_pontos` |
| Duas medidas andam juntas? | dispersão, um ponto por caso, com as medianas | `dispersao_xy`, `matriz_quadrantes` |
| Qual série ganha e qual perde terreno? | painéis pequenos, eixo comum, ordenados | `multiplos` |
| Quem variou mais sobre a própria base? | índice base 100 | `indice` |
| A mistura muda de um grupo para outro? | barras empilhadas que somam o todo | `empilhada100` |
| Qual frente está mais perto de concluir? | progresso contra o alvo | `progresso` |
| Conferir o número exato | tabela | HTML `<table>` |

O catálogo completo, com antiexemplos e exemplos por assunto (vendas, preço, margem,
financeiro, operação, CRM), está em [references/perguntas-e-formas.md](references/perguntas-e-formas.md).

## As regras de desenho

O porquê de cada uma está
em [references/desenho-e-cor.md](references/desenho-e-cor.md).

- **Eixo do zero, sempre.** A altura é proporcional ao dado.
- **Uma cor para o que a mensagem defende.** O resto fica em cinza, e a cor aponta para o
  mesmo item que a manchete nomeia.
- **A cor julga.** A primária do cliente é o que vai bem; a secundária é o alerta.
  Vermelho e verde carregam juízo e só entram quando o dado é de fato bom ou ruim.
- **Nome na ponta, sem legenda de canto.**
- **Três marcas no eixo** bastam.
- **No máximo 8 categorias.** Acima disso, agrupe no vocabulário ou use "Outros", com o
  tamanho do que ficou de fora escrito.
- **Régua para julgar contra**: meta, mediana, ponto de partida.
- **Nenhum dado sai do desenho calado.** O caso extremo fica fora do eixo e dentro da conta,
  escrito na nota.
- **Empate divide o destaque** quando o destaque é o líder.
- **O desenho nasce na largura em que vai aparecer**: `MEIA` (468), `CHEIA` (980) ou `TERCO`
  (313). Encolher SVG por CSS encolhe a letra.

## A marca

O padrão é neutro: preto e branco com cinzas, fonte do sistema, sem logo. A cor viva é a de
quem recebe o material, tirada do tema dele e não estimada, com duas: a que vai bem e a de
alerta. Sem cor definida, o destaque sai em preto e o alerta em vermelho fechado.

```python
from pulso import paleta
paleta.definir_marca('#005e29', '#f26e20')     # antes de desenhar
```

Ou, sem mexer no código: variável `GRAFICOS_CORES="#005e29,#f26e20"`.

### Onde pôr a sua marca

Numa pasta, escolhida nesta ordem: variável `GRAFICOS_MARCA`, `./marca/` na pasta onde o
comando roda, `marca/` na raiz desta skill. Todos os arquivos são opcionais; o que faltar é
omitido, e o material continua saindo (neutro, sem logo, fonte do sistema).

| Arquivo | O que é |
|---|---|
| `logo-fundo-escuro.png` | logo claro, para fundo preto (capa e fecho) |
| `logo-fundo-claro.png` | logo escuro, para fundo branco (canto do slide). Se só um dos dois existir, o outro é gerado dele |
| `fonte.css` | `@font-face` da fonte da marca com os arquivos em base64 (para o PDF não cair na fonte do sistema) |
| `marca.json` | `{"nome": "", "descricao": "", "site": "", "familia": "Nome da fonte", "destaque": "#hex", "alerta": "#hex"}` |
| `simbolo.png` | símbolo ou monograma em contorno, para marca d'água |
| `asterisco.svg` | ornamento do cabeçalho do deck (usa a cor `#0a0a0a`) |
| `capa.jpg` | foto da capa, já recortada e em preto e branco |

A decisão de quais cores e qual fonte usar fica com você; a skill não inventa.
Detalhe de cada arquivo em [references/marca-e-saida.md](references/marca-e-saida.md).

## Como rodar

A pasta da skill é a deste `SKILL.md` (instalada pelo `npx skills`, costuma ficar em
`~/.claude/skills/graficos-que-respondem` ou `~/.agents/skills/graficos-que-respondem`).
Rode tudo da pasta de trabalho de quem pediu, para o material sair lá e não dentro da skill:

```bash
SKILL="$HOME/.claude/skills/graficos-que-respondem"   # ajuste se estiver em outro lugar
python3 "$SKILL/scripts/exemplo.py" --saida ./exemplo --deck      # painel, deck, PDF e PPTX de exemplo
PYTHONPATH="$SKILL/scripts" python3 -m pulso.conferir ./exemplo/painel.html --fotos ./exemplo/fotos
```

Na primeira vez, confira o que falta e instale só o necessário (peça licença antes):
`python3 -c "import PIL, pptx"`, `which pdfunite` e o Google Chrome. Sem Chrome, o painel
HTML sai do mesmo jeito; só o PDF e as fotos ficam de fora, e isso se diz a quem pediu.

O `exemplo.py` monta um painel de margem com dados inventados e é o molde para copiar. O
esqueleto de qualquer entrega é este:

```python
import sys; sys.path.insert(0, '<pasta da skill>/scripts')
from pulso import paleta, formas, pagina, deck, saida
paleta.definir_marca(primaria, secundaria)
bloco = pagina.secao(pergunta, manchete, formas.ponte(passos, paleta.MEIA),
                     pagina.linha_fonte('pedidos do ERP', 'jan a set de 2026', agora))
open('painel.html', 'w').write(pagina.documento('Margem', [bloco]))
```

A API de cada módulo, para copiar em outra skill, está em
[references/modulos.md](references/modulos.md).

Precisa de Python 3.9 ou mais novo com Pillow (só se houver logo ou símbolo), do Google Chrome (caminho em `GRAFICOS_CHROME`, se não for o padrão do macOS), do poppler (`pdfunite`,
`pdfinfo`, `pdftoppm`) e de `python-pptx` para o PPTX.

## Os dois textos de cada bloco

Cada bloco tem dois textos, e só dois:

- **Pergunta**: do negócio, literal e específica. Nomeia a medida, a unidade e o recorte, e
  não fala do desenho: nada de curva, inclinação, quadrante ou eixo.
- **Manchete**: a conclusão, com os números, defensável pelo que está desenhado. Ela abre
  com a resposta.

Embaixo do desenho vai uma linha só, a fonte. Parágrafo explicativo sai da página: o que
não cabe na manchete vai para a fonte, para a nota adesiva do deck ou para fora.

O teste dos cinco segundos: mostre para alguém e pergunte o que ficou. Se a pessoa sair com
uma descoberta, o gráfico prestou; se descrever o desenho, falta trabalho.

## As conferências, antes de mostrar

```bash
python3 -m pulso.conferir pagina.html                 # as oito do HTML
python3 -m pulso.conferir pagina.html --fotos fotos/  # e as três no navegador
```

| Conferência | O que reprova |
|---|---|
| geometria | elemento desenhado fora da moldura do SVG |
| bloco vazio | seção sem desenho nenhum |
| legibilidade | texto que, depois da escala, fica abaixo de 9px na tela |
| manchete | manchete que descreve a forma, sem concluir nada |
| denominador | total repetido dentro do desenho quando já está na manchete |
| pergunta | pergunta sobre o desenho, ou contagem mecânica de caixinha |
| sobreposição | dois textos no mesmo pedaço da tela |
| texto cortado | texto que passa da borda do desenho |
| fotos | a página inteira em 1440 e em 390 px, para ler com os olhos |
| rolagem lateral | a página rola para o lado em alguma largura |
| texto contra gráfico | num bloco, o texto ocupa mais área que o desenho |

As fotos existem para ser abertas: a medida não vê tudo. Leia a de 390 com atenção, porque
o defeito de celular é o que mais passa. A janela do Chrome headless não desce de 500 px,
então a página é medida e fotografada dentro de um iframe da largura exata.

Detalhe de cada uma, e de onde veio, em [references/conferencias.md](references/conferencias.md).

## Sem a ferramenta

Quando não der para rodar Python (no celular, no claude.ai, numa planilha), o método vale
igual: a pergunta escolhe a forma, a manchete conclui com o número, a cor só no que a
manchete nomeia, eixo do zero e linha de fonte. Desenhe na ferramenta que houver.

## O que ela não faz

Não busca dado nem promete data. Quem chama traz o dado contado e responde por ele, e o
material mostra a curva e para onde ela aponta, sem prazo que o time não controla.
