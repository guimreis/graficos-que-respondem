# Gráficos que respondem (graficos-que-respondem)

Uma skill para o Claude fazer gráfico de empresário: começa pela pergunta de negócio
("onde o desconto passou do teto?"), escolhe a forma certa para ela (cascata, ponte de valor,
barras ordenadas, histograma, dispersão e outras 20) e escreve a manchete com a conclusão e o
número. Cor só no que importa, eixo do zero e a fonte do dado embaixo de cada gráfico.

Serve para qualquer dado: vendas, preço, margem, DRE, caixa, operação, CRM. Sai um painel em
HTML (claro e escuro, funciona no celular), e se quiser também deck em PDF e PowerPoint, com a
sua marca ou neutro em preto e branco. Antes de mostrar, ele confere o próprio trabalho: texto
cortado, letra pequena demais, manchete que não conclui nada.

## Como instalar

Você precisa do Claude no computador (claude.ai/download), com o Claude Code.

Peça ao Claude:

```
Instale para mim a skill graficos-que-respondem com o comando
npx skills add guimreis/graficos-que-respondem -g -y
```

Se ele disser que falta o Node.js ou o Python, deixe ele te guiar na instalação. Depois, abra
uma conversa nova.

## Como usar

Abra o Claude na pasta onde está a sua planilha ou base e diga, por exemplo: "faz um painel de
vendas por região respondendo onde precisamos de vendedor". Para ver um exemplo pronto: "roda
o exemplo da skill graficos-que-respondem".

Para usar a sua marca, crie uma pasta `marca/` com `marca.json`
(`{"nome": "", "destaque": "#hex", "alerta": "#hex"}`) e, se quiser, os logos. O que faltar sai
neutro.

## Licença

MIT. Feita por Guilherme Reis.
