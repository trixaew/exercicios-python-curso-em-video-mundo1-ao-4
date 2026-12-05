"""
Exercício Python 106: Faça um mini-sistema que utilize o Interactive Help do Python. O usuário vai digitar o comando e o manual vai aparecer. Quando o usuário digitar a palavra ‘FIM’, o programa se encerrará. Importante: use cores
"""

def titulo(txt, style=0, text=97, back=97):
    print(f'\033[{style};{text};{back}m{"~"*(len(txt)+4)}\n  {txt}\n{"~"*(len(txt)+4)}\n\033[m', end='')

def ajuda(com):
  help(com)

while True:
  titulo('Sistema de ajuda PyHELP', 1, back=42)
  comando = str(input("Digite o comando ou funcao: ")).lower().strip()
  if comando == "fim":
    break
  titulo(f"Acessando o manual do comando '{comando}'", 1, back=44)
  print('\033[0;30;107m')
  ajuda(comando)
titulo('Até Logo!', 1, back=41)
