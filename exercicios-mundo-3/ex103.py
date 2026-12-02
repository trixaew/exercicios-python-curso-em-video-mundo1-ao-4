"""
Exercício Python 103: Faça um programa que tenha uma função chamada ficha(), que receba dois parâmetros opcionais: o nome de um jogador e quantos gols ele marcou. O programa deverá ser capaz de mostrar a ficha do jogador, mesmo que algum dado não tenha sido informado corretamente.
"""

def ficha(nome='', gols=0):
  if nome == "":
    nome = "Desconhecido"
  return f"O jogador {nome} fez {gols} gols"



n = str(input("Nome do jogador(a): "))
g = (input("Gols: "))

if g.isnumeric():
  g =int(g)
else:
    g = 0

print(ficha(n,g))
