"""A marca dentro do material: logo, símbolo, fonte e foto de capa, tudo opcional.

Tudo vai embutido em base64, e nada por URL. Material que baixa imagem da web depende de
internet na hora de imprimir e do site no ar na hora de abrir, e o do cliente não pode
depender de nenhum dos dois.

A marca mora numa pasta, escolhida nesta ordem:

    1. a variável de ambiente GRAFICOS_MARCA
    2. ./marca/ na pasta onde o comando roda
    3. marca/ na raiz desta skill

Arquivos reconhecidos (todos opcionais; o que faltar é simplesmente omitido):

    logo-fundo-escuro.png   logo para fundo escuro (versão clara): capa, fecho
    logo-fundo-claro.png    logo para fundo claro (versão escura): canto do slide
    simbolo.png             símbolo ou monograma em contorno, marca d'água
    asterisco.svg           ornamento que abre o cabeçalho do deck (usa a cor #0a0a0a)
    fonte.css               @font-face da fonte da marca, com os arquivos em base64
    capa.jpg                foto da capa, já recortada e em preto e branco
    marca.json              {"nome": "", "descricao": "", "site": "", "familia": "",
                             "destaque": "#000000", "alerta": "#b03a2e"}

Sem nada disso, o material sai neutro: preto e branco, fonte do sistema, sem logo.
Só um dos dois logos basta: o outro é gerado dele (tingido de preto ou de branco).
"""
import base64
import json
import os
from io import BytesIO

_RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                      '..', '..'))

FAMILIA_PADRAO = 'system-ui,-apple-system,"Segoe UI","Helvetica Neue",Arial,sans-serif'

_MIME = {'.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
         '.svg': 'image/svg+xml', '.webp': 'image/webp'}

_CACHE = {}


def pasta():
    """A pasta da marca em uso, ou None quando não há nenhuma."""
    for p in (os.environ.get('GRAFICOS_MARCA', ''), os.path.join(os.getcwd(), 'marca'),
              os.path.join(_RAIZ, 'marca')):
        if p and os.path.isdir(p):
            return p
    return None


def caminho(nome):
    """O caminho do arquivo da marca, ou None se ele não existe."""
    p = pasta()
    if not p:
        return None
    c = os.path.join(p, nome)
    return c if os.path.isfile(c) else None


def config():
    """O marca.json, ou {} quando não existe ou está ilegível."""
    c = caminho('marca.json')
    if not c:
        return {}
    try:
        return json.load(open(c, encoding='utf-8'))
    except (ValueError, OSError):
        return {}


def _texto(chave, padrao=''):
    return config().get(chave, padrao) or padrao


def nome():
    return _texto('nome')


def casa():
    """A descrição curta que acompanha o logo na capa (vazia se não houver)."""
    return _texto('descricao')


def site():
    return _texto('site')


def familia():
    """A família tipográfica, pronta para `font-family`, com o sistema como reserva."""
    f = _texto('familia')
    return f'"{f}",{FAMILIA_PADRAO}' if f else FAMILIA_PADRAO


# nomes antigos, lidos na hora do uso por quem importou `CASA` e `SITE`
CASA = casa()
SITE = site()


def embutir(arquivo, mime=None):
    """A imagem da pasta da marca como data URI, pronta para `src`; '' se não existe."""
    c = caminho(arquivo)
    if not c:
        return ''
    mime = mime or _MIME.get(os.path.splitext(arquivo)[1].lower(), 'application/octet-stream')
    return f'data:{mime};base64,' + base64.b64encode(open(c, 'rb').read()).decode()


def _tingir(arquivo, rgb, altura=None):
    from PIL import Image
    im = Image.open(caminho(arquivo)).convert('RGBA')
    if altura:
        im = im.resize((round(im.width * altura / im.height), altura), Image.LANCZOS)
    tinta = Image.new('RGBA', im.size, tuple(rgb) + (255,))
    tinta.putalpha(im.getchannel('A'))
    buf = BytesIO()
    tinta.save(buf, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def _reduzir(arquivo, altura):
    from PIL import Image
    im = Image.open(caminho(arquivo)).convert('RGBA')
    im = im.resize((round(im.width * altura / im.height), altura), Image.LANCZOS)
    buf = BytesIO()
    im.save(buf, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def logo_claro(altura=60):
    """O logo para fundo CLARO (canto do slide, página branca); '' se a marca não tem logo.

    Usa `logo-fundo-claro.png`, reduzido. Sem ele, sai do logo de fundo escuro, tingido de
    preto NO ARQUIVO, e não por filtro de CSS: filtro obriga o Chrome a rasterizar a
    imagem na impressão. A altura padrão (60px) é o dobro dos 30px em que ele aparece, o
    que basta para imprimir; o arquivo cheio pesava vinte vezes mais no PDF.
    """
    chave = ('claro', altura, pasta())
    if chave in _CACHE:
        return _CACHE[chave]
    if caminho('logo-fundo-claro.png'):
        r = _reduzir('logo-fundo-claro.png', altura)
    elif caminho('logo-fundo-escuro.png'):
        r = _tingir('logo-fundo-escuro.png', (10, 10, 10), altura)
    else:
        r = ''
    _CACHE[chave] = r
    return r


def logo_escuro():
    """O logo para fundo ESCURO (capa, fecho); '' se a marca não tem logo."""
    if caminho('logo-fundo-escuro.png'):
        return embutir('logo-fundo-escuro.png', 'image/png')
    if caminho('logo-fundo-claro.png'):
        return _tingir('logo-fundo-claro.png', (255, 255, 255))
    return ''


def img_logo(classe, fundo, altura=60):
    """A tag `<img>` do logo, ou '' quando não há logo. `fundo` é 'claro' ou 'escuro'."""
    src = logo_claro(altura) if fundo == 'claro' else logo_escuro()
    if not src:
        return ''
    return f'<img class="{classe}" src="{src}" alt="{nome()}">'


def simbolo(altura=None, cor=None):
    """O símbolo em contorno, para marca d'água; '' se não existe. Com `altura` ou `cor`,
    uma versão reduzida e tingida, que não engorda o PDF."""
    if not caminho('simbolo.png'):
        return ''
    if altura is None and cor is None:
        return embutir('simbolo.png', 'image/png')
    chave = ('s', altura, cor, pasta())
    if chave in _CACHE:
        return _CACHE[chave]
    from PIL import Image
    im = Image.open(caminho('simbolo.png')).convert('RGBA')
    if altura:
        im = im.resize((round(im.width * altura / im.height), altura), Image.LANCZOS)
    if cor:
        c = cor.lstrip('#')
        tinta = Image.new('RGBA', im.size, tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,))
        tinta.putalpha(im.getchannel('A'))
        im = tinta
    buf = BytesIO()
    im.save(buf, 'PNG')
    _CACHE[chave] = 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()
    return _CACHE[chave]


def asterisco(cor='#0a0a0a', tam=18):
    """O ornamento do cabeçalho do deck; '' se a marca não traz `asterisco.svg`."""
    c = caminho('asterisco.svg')
    if not c:
        return ''
    svg = open(c, encoding='utf-8').read()
    svg = svg.replace('#0a0a0a', cor).replace('<svg ', f'<svg width="{tam}" height="{tam}" ', 1)
    return svg.replace('\n', '')


def capa_foto():
    """Nome da foto de capa se existir, senão None."""
    return 'capa.jpg' if caminho('capa.jpg') else None


def fontes():
    """A fonte da marca embutida, em `@font-face` com base64; '' se não há `fonte.css`.

    O `<link>` de fonte da web nem sempre chega a tempo no Chrome headless, e quando não
    chega o PDF sai na fonte do sistema sem avisar ninguém. Página de tela pode usar o
    link; o que vira PDF usa isto.
    """
    c = caminho('fonte.css')
    return open(c, encoding='utf-8').read() if c else ''


# nomes antigos, mantidos para quem copiou a skill
logo_preto, logo_branco, b_outline = logo_claro, logo_escuro, simbolo
