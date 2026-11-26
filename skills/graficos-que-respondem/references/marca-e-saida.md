# Marca e saída

## Os arquivos da marca

Moram na pasta da marca (`GRAFICOS_MARCA`, `./marca/` ou `marca/` na raiz da skill), e
`scripts/pulso/marca.py` os entrega como data URI, embutidos. Todos são opcionais:

| Arquivo | Uso | Função |
|---|---|---|
| `logo-fundo-escuro.png` | logo claro sobre fundo escuro: capa, fecho | `marca.logo_escuro()` |
| `logo-fundo-claro.png` | logo escuro sobre fundo claro: canto do slide | `marca.logo_claro(altura=60)` |
| `simbolo.png` | símbolo em contorno, marca d'água de capa e fundo | `marca.simbolo(altura, cor)` |
| `asterisco.svg` | ornamento que abre o cabeçalho | `marca.asterisco(cor, tam)` |
| `fonte.css` | a fonte da marca em base64 | `marca.fontes()` |
| `capa.jpg` | a foto da capa, recortada e em preto e branco | `deck.capa(..., foto=...)` |
| `marca.json` | nome, descrição, site, família tipográfica, destaque e alerta | `marca.config()` |

Sem arquivo, a função devolve texto vazio e o desenho segue: o slide sai sem logo, na fonte
do sistema, sem foto de capa. Com só um dos dois logos, o outro é gerado dele, tingido no
próprio arquivo.

**Tudo embutido, nada por URL.** Material que baixa imagem da web depende de internet na hora
de imprimir e do site no ar na hora de abrir.

**O logo fica preto no próprio arquivo, sem filtro de CSS.** Filtro obriga o Chrome a
rasterizar a imagem na impressão. E ele é reduzido ao dobro do tamanho em que aparece: o
arquivo cheio pesava vinte vezes mais no PDF.

**O recorte e o preto e branco da foto da capa (`capa.jpg`) vêm prontos no arquivo.** Fazer isso no CSS
obriga o Chrome a rasterizar a foto inteira em alta, e o PDF engorda 2 MB, o que estoura o
limite de anexo de e-mail.

## A tipografia

A fonte da marca em tudo (`familia` do `marca.json`), com a do sistema como reserva. Título
em Black (900), manchete em 600, texto discreto em 400, quando a fonte tem esses pesos. A
fonte vai embutida (`marca.fontes()` dentro do `<style>`, o que `pagina.cabeca` e o deck já
fazem): o link de fonte da web nem sempre chega a tempo no Chrome headless, e o PDF sai na
fonte do sistema sem avisar ninguém.

A descrição curta da marca (`descricao` do `marca.json`) acompanha o logo na capa.

## O HTML autocontido, claro e escuro

`pagina.documento(titulo, blocos, rodape)` monta a página inteira: grade de duas colunas,
bloco em faixa cheia com `larga=True`, uma coluna só abaixo de 860 px. O tema tem quatro
variáveis (`--ink`, `--papel`, `--txt`, `--linha`), segue o `prefers-color-scheme` e pode ser
forçado com `data-theme="dark"` ou `"light"` no `<html>`.

O SVG sai com a cor escrita nele, para funcionar fora da página. No escuro, o preto da tinta
e o cinza da grade sumiriam sobre o papel escuro; `pagina.CSS_SVG_TEMA` troca só essas duas
cores neutras pelo tema, e a cor do cliente fica como está.

## O deck, 1920x1080

`scripts/pulso/deck.py`, no formato de deck institucional:

| Lugar | O que vai |
|---|---|
| cabeçalho | asterisco, número, régua, o bloco e a PERGUNTA de negócio, e o logo no canto |
| título, à esquerda | a RESPOSTA, conclusiva sozinha |
| abaixo do título | a nota adesiva "Como ler este gráfico", quando a forma pede leitura |
| metade direita | o desenho, com régua única de tamanho entre todos |
| rodapé | a fonte do dado, a classificação do material e a página |

**A resposta se sustenta sem a pergunta ao lado.** "Sim: 136 na segunda metade" não diz sim
para quê.

**O logo (quando existe) vai em todo slide de conteúdo**, e não na capa nem no fecho, que já
têm a marca inteira.

**O desenho do slide é o mesmo do painel, byte a byte.** `deck.partes(secao)` quebra o bloco
que `pagina.secao` montou, e o slide leva o desenho inteiro. Assim o cliente vê exatamente o
gráfico que passou pelas conferências.

**Um gráfico por slide.** Tabela longa quebra em slides de cinco linhas
(`deck.slides_tabela`): no palco de 1080 px a tabela era cortada na quinta linha, sem aviso.

### A nota adesiva

Cinza bem escuro, texto branco, canto dobrado e uma tachinha na cor primária do cliente,
posta por posição absoluta: o título fica exatamente onde estava.

- Ela ensina a ler o TIPO de gráfico, com texto genérico, sem os números do slide.
- Só na primeira vez que o tipo aparece no material (`deck.JA_EXPLICADO`).
- Nem toda forma pede nota: o mapa de calor se lê sozinho (`deck.SEM_NOTA`).
- A de leitura fica sob a manchete; a de glossário (`glossario={'WSJF': '...'}`) vai para
  baixo do desenho, perto do número que explica.

### O fecho

O fecho é um obrigado, sem repetir a tese. Assinatura ou convite repetido em todo slide passa
por moldura e ninguém clica; se houver um, vai por inteiro no fecho (`deck.fecho(..., link=...)`).

## O PDF, por Chrome headless

`saida.para_pdf(html, pdf)` para o deck, `saida.pagina_para_pdf(html, pdf)` para página única
(relatório A4 com `@page{size:A4;margin:0}`).

**Nunca pelo "Salvar como PDF".** O diálogo de impressão ignora o `@page`, força A4, mete
margem e entrega um arquivo diferente do HTML.

**A impressão sai em lotes de dez.** O Chrome para de imprimir por volta da décima primeira
página de 1920x1080, sem erro nenhum: um deck de 22 slides virava um PDF de 11. O script
costura os lotes com `pdfunite` e CONFERE a contagem, falhando alto quando não bate.

Toda vez que o PDF é regerado para validação, abra o arquivo (`open deck.pdf`) e olhe.

## O PPTX

`saida.para_pptx(pdf, pptx)`: cada página do PDF entra como a imagem de um slide 16:9. Redesenhar
os gráficos em formas do PowerPoint daria um arquivo editável e um desenho diferente do que
foi conferido. Entre editável e fiel, vale fiel.
