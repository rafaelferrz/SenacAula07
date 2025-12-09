#mostrar na tela os inteiros de 1 a 100
numeros_lista = [i for i in range(1,101)]
print("Números de 1 a 100 com Lista")
print(numeros_lista)

numeros_tupla = tuple(i for i in range(1,101))
print("Números de 1 a 100 com Tupla")
print(numeros_tupla)

numeros_set = {i for i in range(1,101)}
print("Números de 1 a 100 com Set")
print(numeros_set)

numeros_dicionario = {i: i for i in range(1,101)}
print("Números de 1 a 100 com Dicionario")
print(numeros_dicionario)