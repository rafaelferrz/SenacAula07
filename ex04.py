def cargos(sal_bruto):
    if sal_bruto >= 3000:
        return "Acionista"
    elif sal_bruto >= 2000:
        return "Gerente"
    else:
        return "Vendedor"

def bonus(sal_bruto):
    if sal_bruto >= 1240:
        return sal_bruto + 700
    else:
        return sal_bruto + 500

def transporte(sal_bruto):
    if sal_bruto >= 1500:
        return sal_bruto * 0.06
    else:
        return sal_bruto * 0.05

def desconto(sal_bruto):
    if sal_bruto >= 1800:
        return sal_bruto * 0.11
    else:
        return sal_bruto * 0.09

i = "S"

while i == "S":
    print("Calculadora de Salário Líquido\n")
    nome = str(input("Digite o nome: "))
    sal_bruto = float(input("Digite o salário bruto: "))
    cargo = cargos(sal_bruto)
    bonificacao = bonus(sal_bruto) - sal_bruto
    vt = transporte(sal_bruto)
    inss = desconto(sal_bruto)
    sal_liq = sal_bruto - (inss + vt) + bonificacao

    print(f"Dados de fulano:\nNome: {nome} \nCargo: {cargo}\nBônus: {bonificacao}\nVT: {vt}\nINSS: {inss}\nSalário Líquido: {sal_liq}")
    i = str(input("Deseja tentar novamente? (S/N) \n")).upper()
