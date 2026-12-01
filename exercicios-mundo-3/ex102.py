"""
Exercício Python 102: Crie um programa que tenha uma função fatorial() que receba dois parâmetros: o primeiro que indique o número a calcular e outro chamado show, que será um valor lógico (opcional) indicando se será mostrado ou não na tela o processo de cálculo do fatorial.
"""

def fatorial(a = int, show=False):
  """
  Calcula o fatorial de um numero.
  parametro a: O numero a ser calculado
  parametro show: (opcional) Mostra ou nao a conta
  parametro return: O valor do fatorial de um numero a
  """
  fatorial = 1 

  for c in range(a, 0, -1): 
    fatorial *= c 
    if show: 
      if c != 1: 
        print(f"{c} x ", end='')
      else:
        print(f"{c} = ", end='')
  return f"{fatorial}" 


print(fatorial(5, show=True))
