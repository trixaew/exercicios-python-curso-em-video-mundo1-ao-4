"""
Exercício Python 107: Crie um módulo chamado moeda.py que tenha as funções incorporadas aumentar(), diminuir(), dobro() e metade(). Faça também um programa que importe esse módulo e use algumas dessas funções.
"""

import moeda

preço = float(input("Informe um preço R$:  "))
print(f"O valor aumentado em 10% é de R${moeda.aumentar(preço, 10)} ")
print(f"O valor diminuido em 10% é de R${moeda.diminuir(preço, 10)}")
print(f"A metade do valor é de R${moeda.metade(preço)}")
print(f"O dobro do valor é de R${moeda.dobro(preço):.2f}")
