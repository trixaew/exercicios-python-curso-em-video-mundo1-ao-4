"""
Exercício Python 104: Crie um programa que tenha a função leiaInt(), que vai funcionar de forma semelhante ‘a função input() do Python, só que fazendo a validação para aceitar apenas um valor numérico. Ex: n = leiaInt(‘Digite um n: ‘)
"""

def leiaInt(msg):
  num = input(msg)

  while not num.isnumeric():
    print("valor invalido! Digite um numero inteiro valido")
    num = input(msg)
  return num


n = leiaInt("Digite um numero: ")
print(f"Voce acabou de digitar o numero {n}")
