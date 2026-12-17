#aumentar(), diminuir(), metade(), dobro()

def aumentar(n=0, taxa=0, forma=False):
    resu = n + (n * taxa / 100)
    return resu  if forma == False else moeda(resu)

def diminuir(n=0, taxa=0, forma=False):
    resu = n - (n * taxa / 100)
    return resu if forma == False else moeda(resu)

def metade(n=0, forma=False):
    resu = n / 2
    return resu if forma == False else moeda(resu)

def dobro(n=0, forma=False):
    resu = n * 2
    return resu if forma == False else moeda(resu)

def moeda(n=0, moeda= 'R$'):
    return f"{moeda}{n:.2f}".replace('.', ',')

def resumo(n=0, taxaa=10, redu=5):
    print("-"*30)
    print("Resumo do valor".center(30))
    print("-"*30)
    print(f"Preço analisado: {moeda(n)}")
    print("-"*30)
    print(f"Dobro do preço: \t{dobro(n, True)}")
    print(f"Metade do preço: \t{metade(n, True)}")
    print(f"{taxaa}% de aumento: \t{aumentar(n, taxaa, True)}")
    print(f"{redu}% de redução: \t{diminuir(n, redu, True)}")
    print("-"*30)

#preco = int(input("Informe um preço: "))
#print(aumentar(preco, 10))
#print(diminuir(preco, 10))
#print(metade(preco))
#print(dobro(preco)) 
