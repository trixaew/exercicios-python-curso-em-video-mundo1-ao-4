"""
Exercício Python 105: Faça um programa que tenha uma função notas() que pode receber várias notas de alunos e vai retornar um dicionário com as seguintes informações:

Quantidade de notas

A maior nota

A menor nota

A média da turma

A situação (opcional)
"""

def notas(*n, situ=False):
  """
  A funcão notas é para armazenar as notas de um aluno podendo mostrar sua situação.
  parametro *n: uma ou mais notas podem ser aceitas
  parametro situ: valor opcional, indicando a situação dos alunos
  parametro return: dicionario com varias informacoes
  """
  media = sum(n)/len(n)
  boletim = {"Total": len(n), "Maior": max(n), "Menor": min(n), "Media": media }
  if situ:
    if media <= 5:
      boletim["Situação"] = "Ruim"
    elif media > 5 and media < 7:
      boletim["Situação"] = "Razoavel"
    else:
      boletim["Situação"] = "Boa"
  return boletim

resp = notas(8.5, 7.5, 8.5, 4.5, situ=True)
print(resp)
