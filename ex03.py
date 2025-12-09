##IMC = PESO / (ALTURA * ALTURA)

def calculo(a,b):
    return a/(b*b)

def resultado(imc):
    if imc < 16.9:
        return "Muito abaixo do peso"
    elif imc < 18.4:
        return "Abaixo do peso"
    elif imc < 24.9:
        return "Peso normal"
    elif imc < 29.9:
        return "Acima do peso"
    elif imc < 34.9:
        return "Obesidade grau I"
    elif imc < 40:
        return "Obesidade grau II"
    else:
        return "Obesidade grau III"

i = "S"
while i == "S":
    print("Calculadora de IMC")
    h = float(input("Altura: "))
    p = float(input("Peso: "))
    imc = calculo(p,h)
    r = resultado(imc)

    print(f"Peso: {p} \nAltura: {h} \nIMC: {imc:.2f} \nResultado: {r}")
    
    i = input("Deseja continuar? (S/N)\n").upper()