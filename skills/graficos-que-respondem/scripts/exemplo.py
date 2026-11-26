#!/usr/bin/env python3
"""Painel e deck de EXEMPLO, com dados inventados de vendas e margem, para ver a skill inteira
funcionando e copiar o jeito de montar. Nenhum número aqui é de cliente.

    python3 exemplo.py --saida /tmp/exemplo            # painel.html
    python3 exemplo.py --saida /tmp/exemplo --deck     # e deck.html, deck.pdf, deck.pptx

Depois, as conferências:

    python3 -m pulso.conferir /tmp/exemplo/painel.html --fotos /tmp/exemplo/fotos
"""
import os
import random
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pulso import paleta  # noqa: E402

# a cor do cliente vem antes de qualquer desenho; aqui, um verde e um laranja de exemplo
paleta.definir_marca('#005e29', '#f26e20')

from pulso import deck, formas, pagina, saida  # noqa: E402
from pulso.paleta import CHEIA, MEIA  # noqa: E402


def dados():
    """Uma base de pedidos de mentira, fixa pela semente, para o exemplo sair sempre igual."""
    rnd = random.Random(7)
    regioes = ['Sul', 'Sudeste', 'Centro-Oeste', 'Nordeste', 'Norte']
    pedidos = []
    for k in range(240):
        reg = rnd.choice(regioes)
        desconto = max(0, rnd.gauss(6 if reg != 'Nordeste' else 11, 3))
        valor = rnd.uniform(2_000, 40_000)
        pedidos.append({'regiao': reg, 'desconto': desconto, 'valor': valor,
                        'mes': rnd.randint(1, 9)})
    return pedidos


def montar(agora):
    ped = dados()
    fonte = lambda recorte: pagina.linha_fonte('base de exemplo, dados inventados', recorte, agora)
    blocos = []

    receita = sum(p['valor'] for p in ped)
    desc_med = sorted(p['desconto'] for p in ped)[len(ped) // 2]
    blocos.append(pagina.secao(
        'A operação está no ritmo do plano?',
        f'Sim na receita, não na margem: 94% da receita do plano, e 82% da margem.',
        formas.kpis([
            {'rotulo': 'Receita', 'valor': f'R$ {formas.br(receita / 1e6, 1)} mi', 'regua': 'plano: R$ 5,0 mi'},
            {'rotulo': 'Margem realizada', 'valor': '82%', 'regua': 'da margem planejada', 'cor': paleta.ALERTA},
            {'rotulo': 'Desconto mediano', 'valor': f'{formas.br(desc_med, 1)}%', 'regua': 'teto da política: 8%'},
            {'rotulo': 'Pedidos', 'valor': str(len(ped)), 'regua': 'mesmo período de 2025: 221'},
        ], MEIA, cols=2),
        fonte(f'{len(ped)} pedidos de jan a set')))

    blocos.append(pagina.secao(
        'Para onde vai cada real do preço?',
        'A margem fica com 15,8% do preço, e um terço dela foi cedido em desconto.',
        formas.composicao([
            {'nome': 'Custo do produto', 'valor': 52.0}, {'nome': 'Despesas', 'valor': 12.0},
            {'nome': 'Tributos', 'valor': 20.2},
            {'nome': 'Margem', 'valor': 15.8, 'hachura': 5.4},
        ], MEIA, destaque='Margem', formato=lambda v: formas.br(v, 1) + ' p.p.',
            total_rot='do preço cheio'),
        fonte('preço médio ponderado, jan a set')))

    blocos.append(pagina.secao(
        'A margem planejada chegou ao pedido?',
        'Não: chegaram 82% da margem planejada, e 12 pontos foram cedidos em desconto.',
        formas.desempenho(82, 12, 100, MEIA, rot_realizado='realizada'),
        fonte('margem sobre o custo standard')))

    blocos.append(pagina.secao(
        'Quanto do preço cheio vira receita líquida?',
        'De cada R$ 100 de preço cheio, R$ 71 viram receita líquida; o desconto leva R$ 8.',
        formas.ponte([('Preço cheio', 100, 'total'), ('Desconto', 8, 'menos'),
                      ('Impostos', 18, 'menos'), ('Frete', 3, 'menos'),
                      ('Líquido', 71, 'total')], MEIA, destaque='Desconto'),
        fonte('média por R$ 100 faturados')))

    fora = {}
    for p in ped:
        fora[p['regiao']] = fora.get(p['regiao'], 0) + (p['desconto'] > 8)
    pior = max(fora, key=fora.get)
    n_fora = sum(fora.values())
    blocos.append(pagina.secao(
        'Onde o desconto está fora da política?',
        f'No {pior}: {fora[pior]} dos {n_fora} pedidos acima do teto de 8% de desconto.',
        formas.barras_deitadas(list(fora.items()), MEIA, destaque=pior,
                               cor_destaque=paleta.ALERTA),
        fonte('pedidos com desconto acima de 8%, por região')))

    todos = [p['desconto'] for p in ped]
    blocos.append(pagina.secao(
        'O desconto alto é exceção ou é rotina?',
        'É exceção: metade dos pedidos leva até 7%, e só 1 em 10 passa de 12%.',
        formas.tira_pontos([round(x, 1) for x in todos], MEIA, '%', 'cada ponto é um pedido'),
        fonte(f'os {len(ped)} pedidos')))

    ent = [3, 5, 2, 6, 4, 7, 3, 5, 4]
    sai = [1, 2, 4, 1, 3, 2, 5, 2, 1]
    rot = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set']
    blocos.append(pagina.secao(
        'A carteira de clientes está crescendo?',
        f'Sim: a carteira foi de 40 para {40 + sum(ent) - sum(sai)} clientes ativos, com {sum(ent)} entradas e {sum(sai)} saídas.',
        formas.cascata(40, ent, sai, rot, 'mes', CHEIA, textos={
            'aria': 'Cascata da carteira: partiu de {inicio}, entraram {ent}, saíram {sai}, e parou em {fim}',
            'partida': 'partida: {inicio} clientes, acima da linha tracejada a carteira cresceu',
            'melhor': 'maior saída num {uni}: {maior} clientes'}),
        fonte('clientes com pedido nos últimos 90 dias'), larga=True))
    return blocos


def main():
    arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
    pasta = arg('--saida', 'exemplo')
    os.makedirs(pasta, exist_ok=True)
    agora = datetime(2026, 9, 29, 12, 0, tzinfo=timezone.utc)
    blocos = montar(agora)
    painel = os.path.join(pasta, 'painel.html')
    open(painel, 'w', encoding='utf-8').write(pagina.documento(
        'Margem de exemplo', blocos,
        rodape='Dados inventados para exemplo da skill graficos-que-respondem.'))
    print(f'{painel}: {len(blocos)} blocos')

    if '--deck' in sys.argv:
        slides = [deck.capa(f'RELATÓRIO DE MARGEM · EXEMPLO · {agora:%d/%m/%Y}',
                            'Onde a margem está hoje',
                            'O que o desconto levou, onde ele se concentra e o que fazer.',
                            'Dados inventados para exemplo')]
        for k, b in enumerate(blocos, start=2):
            perg, manch, desenho, fonte, ler = deck.partes(b)
            slides.append(deck.slide('Margem', perg, manch, desenho, fonte, k, ler))
        slides.append(deck.fecho(f'base de exemplo · {agora:%d/%m/%Y}'))
        html = os.path.join(pasta, 'deck.html')
        open(html, 'w', encoding='utf-8').write(deck.render('Relatório de margem', slides))
        pdf = saida.para_pdf(html, os.path.join(pasta, 'deck.pdf'))
        pptx, n = saida.para_pptx(pdf, os.path.join(pasta, 'deck.pptx'))
        print(f'{html}, {pdf}, {pptx}: {n} slides')


if __name__ == '__main__':
    main()
