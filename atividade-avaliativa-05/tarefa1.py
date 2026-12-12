# Júlio César de Paula Júnior

# Algoritmo em forma narrativa da função classificar_imc:
# Parâmetro: imc (número real).
# Retorno: texto contendo a classificação do IMC.
#
# Passo 1: Receber o valor do IMC.
# Passo 2: Se o IMC for menor que 18.5, retornar "Abaixo do peso".
# Passo 3: Caso contrário, se for menor que 25, retornar "Peso normal".
# Passo 4: Caso contrário, se for menor que 30, retornar "Sobrepeso".
# Passo 5: Caso contrário, retornar "Obesidade".


def ler_valor_positivo(mensagem):
    valor = float(input(mensagem))

    while valor <= 0:
        valor = float(input("Valor inválido. " + mensagem))

    return valor


def calcular_imc(peso, altura):
    return peso / (altura ** 2)


def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidade"


def main():
    resposta = "S"

    while resposta == "S":
        nome = input("Nome: ")
        peso = ler_valor_positivo("Peso (kg): ")
        altura = ler_valor_positivo("Altura (m): ")

        imc = calcular_imc(peso, altura)
        classificacao = classificar_imc(imc)

        print(f"{nome}: IMC = {imc:.1f} ({classificacao})")

        resposta = input("Deseja calcular outro IMC (S/N)? ").upper()


main()