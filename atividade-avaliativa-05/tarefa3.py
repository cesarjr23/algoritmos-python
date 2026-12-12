# Júlio César de Paula Júnior


def fatorial(numero):
    resultado = 1

    for i in range(1, numero + 1):
        resultado *= i

    return resultado


def permutacao(n):
    return fatorial(n)


def arranjo(n, p):
    return fatorial(n) // fatorial(n - p)


def combinacao(n, p):
    return fatorial(n) // (fatorial(p) * fatorial(n - p))


def ler_inteiro(mensagem, minimo, maximo):
    valor = int(input(mensagem))

    while valor < minimo or valor > maximo:
        valor = int(input(f"Inválido ({minimo} a {maximo}). {mensagem}"))

    return valor


def mostrar_menu():
    print("------------------------------")
    print("1 - Permutação")
    print("2 - Arranjo")
    print("3 - Combinação")
    print("0 - Sair")
    print("------------------------------")


def main():
    opcao = -1

    while opcao != 0:
        mostrar_menu()
        opcao = int(input("Opção: "))

        if opcao == 1:
            n = ler_inteiro("n: ", 0, 20)

            resultado = permutacao(n)

            print(f"P({n}) = {resultado}")

        elif opcao == 2:
            n = ler_inteiro("n: ", 0, 20)
            p = ler_inteiro("p: ", 0, n)

            resultado = arranjo(n, p)

            print(f"A({n}, {p}) = {resultado}")

        elif opcao == 3:
            n = ler_inteiro("n: ", 0, 20)
            p = ler_inteiro("p: ", 0, n)

            resultado = combinacao(n, p)

            print(f"C({n}, {p}) = {resultado}")

        elif opcao != 0:
            print("Opção inválida!")

    print("Fim do programa.")


main()