def somar(a,b):   #def define uma função, que nada mais é do que blocos de comandos
    return a + b

def sub(a,b):
    return a - b

def mult(a,b):
    return a * b

def div(a,b):
    return a/b

def med(a,b):
    return (a+b)/2

num1 = int(input("Digite um número inteiro: "))
num2 = int(input("Digite outro número inteiro: "))

soma = somar(num1, num2)
subtracao = sub(num1, num2)
multiplicacao = mult(num1, num2)
divisao = div(num1, num2)
media = med(num1, num2)

print(f"Soma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")
print(f"Divisão: {divisao}")
print(f"Média: {media}")
    