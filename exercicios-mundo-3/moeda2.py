#aumentar(), diminuir(), metade(), dobro()

def aumentar(n=0, taxa=0):
    resu = n + (n * taxa / 100)
    return resu

def diminuir(n=0, taxa=0):
    resu = n - (n * taxa / 100)
    return resu

def metade(n=0):
    resu = n / 2
    return resu

def dobro(n=0):
    resu = n * 2
    return resu

def moeda(n=0, moeda= 'R$'):
    return f"{moeda}{n:.2f}".replace('.', ',')


#preco = int(input("Informe um preço: "))
#print(aumentar(preco, 10))
#print(diminuir(preco, 10))
#print(metade(preco))
#print(dobro(preco)) 
