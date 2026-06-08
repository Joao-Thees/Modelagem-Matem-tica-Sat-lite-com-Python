# Modelagem da Eficiência de Sinal de Satélite

Este projeto faz parte de um trabalho de matemática onde a ideia era usar
cálculo de verdade pra resolver um problema prático: descobrir a melhor altura
para instalar uma antena de satélite.

## A ideia

A eficiência do sinal em função da altura é modelada por uma função polinomial:

```
E(x) = -x⁶/6 + 15x⁵/5 - 85x⁴/4 + 225x³/3 - 274x²/2 + 120x
```

Pra achar as alturas "interessantes" (onde o sinal é mais estável ou mais
instável), eu preciso dos pontos críticos, ou seja, onde a derivada `E'(x)`
se anula. O problema é que resolver `E'(x) = 0` na mão dá um polinômio de grau 5,
que não tem fórmula fechada. Então usei o **método de Newton-Raphson** pra
encontrar essas raízes numericamente.

Depois que acho cada ponto crítico, classifico ele (máximo ou mínimo local)
usando o critério da segunda derivada `E''(x)`.

## O que o programa faz

- Encontra os 5 pontos críticos da função no intervalo (0, 6) com Newton-Raphson;
- Mostra a tabela com cada ponto, o valor da função e a classificação;
- Imprime as iterações detalhadas, pra dar pra ver o método convergindo passo a passo;
- No final, dá uma recomendação de altura pra instalar a antena, levando em conta
  não só a matemática mas também o custo estrutural (quanto mais alto, mais caro).

A conclusão foi que a melhor altura é **x = 2 (ou seja, 200 metros)**: é um mínimo
local estável e o mais barato entre as opções válidas.

## Como rodar

Não precisa instalar nada, é Python puro. Só rodar:

```
python main.py
```

## Arquivos

- `main.py` — o código com toda a modelagem e o Newton-Raphson;
- `relatorio_antena(1).docx` — o relatório escrito do trabalho.
