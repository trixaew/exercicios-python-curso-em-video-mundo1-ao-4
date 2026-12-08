"""
Exercício Python 108: Adapte o código do desafio #107, criando uma função adicional chamada moeda() que consiga mostrar os números como um valor monetário formatado.
"""

import moeda

preço = float(input("Informe um preço R$:  "))
print(f"O valor aumentado em 10% é de {moeda.moeda(moeda.aumentar(preço, 10))} ")
print(f"O valor diminuido em 10% é de {moeda.moeda(moeda.diminuir(preço, 10))}")
print(f"A metade do valor é de {moeda.moeda(moeda.metade(preço))}")
print(f"O dobro do valor é de {moeda.moeda(moeda.dobro(preço))}")
