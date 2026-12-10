"""
Exercício Python 109: Modifique as funções que form criadas no desafio 107 para que elas aceitem um parâmetro a mais, informando se o valor retornado por elas vai ser ou não formatado pela função moeda(), desenvolvida no desafio 108.
"""

import moeda

preço = float(input("Informe um preço R$:  "))
print(f"O valor aumentado em 10% é de {(moeda.aumentar(preço, 10, True))} ")
print(f"O valor diminuido em 10% é de {(moeda.diminuir(preço, 10))}")
print(f"A metade do valor é de {(moeda.metade(preço))}")
print(f"O dobro do valor é de {(moeda.dobro(preço))}")
