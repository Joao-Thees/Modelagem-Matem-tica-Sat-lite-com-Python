"""
Modelagem da Eficiencia de Sinal de Satelite
E(x) = -x^6/6 + 15x^5/5 - 85x^4/4 + 225x^3/3 - 274x^2/2 + 120x

Metodo de Newton-Raphson para encontrar pontos criticos (zeros de E'(x))

DEPENDENCIAS: nenhuma (apenas Python puro, sem instalar nada)
"""

import math

# DEFINICAO DAS FUNCOES

def E(x):
    """Funcao de eficiencia do sinal."""
    return -x**6/6 + 15*x**5/5 - 85*x**4/4 + 225*x**3/3 - 274*x**2/2 + 120*x

def dE(x):
    """Primeira derivada de E(x) — usada como f(x) no Newton-Raphson."""
    return -x**5 + 15*x**4 - 85*x**3 + 225*x**2 - 274*x + 120

def d2E(x):
    """Segunda derivada de E(x) — usada como f'(x) no Newton-Raphson."""
    return -5*x**4 + 60*x**3 - 255*x**2 + 450*x - 274

# METODO DE NEWTON-RAPHSON
def newton_raphson(x0, tol=1e-10, max_iter=100, verbose=False):
    """
    Encontra um zero de E'(x) usando o metodo de Newton-Raphson.

    Parametros
    ----------
    x0       : chute inicial
    tol      : tolerancia de convergencia (padrao: 1e-10)
    max_iter : numero maximo de iteracoes (padrao: 100)
    verbose  : se True, imprime cada iteracao (padrao: False)

    Retorna
    -------
    x        : raiz aproximada
    iteracoes: numero de iteracoes ate convergencia
    historico: lista com todos os valores x_k
    """
    x = x0
    historico = [x]

    if verbose:
        print("{:>5} {:>18} {:>16} {:>16}".format(
            "Iter", "x_k", "E'(x_k)", "x_k+1"))
        print("-" * 60)

    for i in range(max_iter):
        f_val  = dE(x)
        df_val = d2E(x)

        if abs(df_val) < 1e-14:
            print("Aviso: derivada segunda nula em x={:.6f}. Interrompendo.".format(x))
            break

        x_novo = x - f_val / df_val

        if verbose:
            print("{:>5} {:>18.10f} {:>16.8f} {:>16.10f}".format(
                i + 1, x, f_val, x_novo))

        historico.append(x_novo)

        if abs(x_novo - x) < tol:
            x = x_novo
            break

        x = x_novo

    return x, len(historico) - 1, historico



# CLASSIFICACAO DO PONTO CRITICO


def classificar(x):
    """Classifica o ponto critico pelo critério da segunda derivada."""
    v = d2E(x)
    if v < 0:
        return "Maximo local"
    elif v > 0:
        return "Minimo local"
    else:
        return "Ponto de inflexao"



# EXECUCAO PRINCIPAL


if __name__ == "__main__":

    print("=" * 65)
    print("   MODELAGEM DE EFICIENCIA DE SINAL - NEWTON-RAPHSON")
    print("=" * 65)
    print()
    print("E(x)   = -x^6/6 + 15x^5/5 - 85x^4/4 + 225x^3/3 - 274x^2/2 + 120x")
    print("E'(x)  = -x^5 + 15x^4 - 85x^3 + 225x^2 - 274x + 120")
    print("E''(x) = -5x^4 + 60x^3 - 255x^2 + 450x - 274")
    print()

    # Chutes iniciais escolhidos para cobrir os 5 pontos criticos em (0, 6):
    # x=1 <- x0=0.3 | x=2 <- x0=1.5 | x=3 <- x0=2.8 | x=4 <- x0=4.5 | x=5 <- x0=4.8
    chutes = [0.3, 1.5, 2.8, 4.5, 4.8]

    pontos_criticos = []

    for x0 in chutes:
        raiz, iters, hist = newton_raphson(x0, verbose=False)

        if 0 < raiz < 6:
            novo = all(abs(raiz - r[0]) > 1e-5 for r in pontos_criticos)
            if novo:
                pontos_criticos.append((raiz, iters, hist, x0))

    pontos_criticos.sort(key=lambda t: t[0])

    # Tabela de resultados 
    print("{:>10} {:>12} {:>12} {:>12}  {:<22} {:>6}".format(
        "x critico", "E(x)", "E'(x)", "E''(x)", "Classificacao", "Iters"))
    print("-" * 82)
    for x_c, iters, _, x0 in pontos_criticos:
        print("{:>10.4f} {:>12.6f} {:>12.2e} {:>12.6f}  {:<22} {:>6}".format(
            x_c, E(x_c), dE(x_c), d2E(x_c), classificar(x_c), iters))

    # Iteracoes detalhadas 
    print()
    print("-" * 65)
    print("  ITERACOES DETALHADAS DO NEWTON-RAPHSON")
    print("-" * 65)

    for x_c, iters, hist, x0 in pontos_criticos:
        print("\nChute x0 = {}  =>  x* = {:.10f}  ({})".format(
            x0, x_c, classificar(x_c)))
        print("{:>5} {:>18} {:>16}".format("Iter", "x_k", "|x_k - x*|"))
        print("-" * 44)
        for k, xk in enumerate(hist):
            print("{:>5} {:>18.10f} {:>16.2e}".format(k, xk, abs(xk - x_c)))

    # Recomendacao 
    print()
    print("=" * 65)
    print("  RECOMENDACAO DE ALTURA PARA INSTALACAO DA ANTENA")
    print("=" * 65)
    print()

    minimos = [(x_c, iters) for x_c, iters, _, _ in pontos_criticos if d2E(x_c) > 0]

    print("Minimos locais identificados (regioes estaveis):")
    for x_c, _ in minimos:
        print("  x = {:.0f} centenas de metros  =>  E(x) = {:.4f}".format(
            x_c, E(x_c)))

    print()
    print("Ambos os minimos tem eficiencia identica (E = 37.3333) e mesma")
    print("estabilidade (E''= +6.00). O criterio de desempate e o custo")
    print("estrutural, que cresce com a altura. Portanto:")
    print()
    print("  >>> Altura recomendada: x = 2 centenas de metros (200 m) <<<")
    print()
    print("  - Minimo local: E''(2) = +6.00 > 0 (regiao de baixa variacao)")
    print("  - Eficiencia: E(2) = {:.4f}".format(E(2)))
    print("  - Menor custo estrutural entre os dois minimos validos (x=2 < x=4)")
    print()
    print("=" * 65)
    print("  Execucao concluida com sucesso!")
    print("=" * 65)