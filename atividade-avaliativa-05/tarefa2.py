# Júlio César de Paula Júnior


def contar_divisores(numero):
    quantidade = 0

    for divisor in range(1, numero + 1):
        if numero % divisor == 0:
            quantidade += 1

    return quantidade


def eh_primo(numero):
    return numero > 1 and contar_divisores(numero) == 2


def ler_inteiro_positivo(mensagem):
    valor = int(input(mensagem))

    while valor < 1:
        valor = int(input("Valor inválido. " + mensagem))

    return valor


def main():
    inicio = ler_inteiro_positivo("Início do intervalo: ")
    fim = ler_inteiro_positivo("Fim do intervalo: ")

    while fim < inicio:
        print("O fim deve ser maior ou igual ao início.")
        fim = ler_inteiro_positivo("Fim do intervalo: ")

    quantidade = 0

    for numero in range(inicio, fim + 1):
        if eh_primo(numero):
            print(numero)
            quantidade += 1

    print(f"Quantidade de primos entre {inicio} e {fim}: {quantidade}")


main()