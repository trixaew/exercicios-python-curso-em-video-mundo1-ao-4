"""
Exercício Python 101: Crie um programa que tenha uma função chamada voto() que vai receber como parâmetro o ano de nascimento de uma pessoa, retornando um valor literal indicando se uma pessoa tem voto NEGADO, OPCIONAL e OBRIGATÓRIO nas eleições.
"""

def voto(num):
  from datetime import date
  idade = date.today().year - num

  if idade >= 18 and idade <= 69:
    return f"Com {idade} anos: Voto obrigatorio"
  elif (idade >= 16 and idade < 18) or idade >= 70:
    return f"Com {idade} anos: Voto opcional"
  else:
    return f"Com {idade} anos: Voce ainda nao pode votar"

ano = int(input("Em que ano voce nasceu: "))
print(voto(ano))
