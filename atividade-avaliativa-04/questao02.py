faturamento = 0
total_ingressos = 0
total_inteira = 0
total_meia = 0
total_vip = 0
maior_atendimento = 0
atendimentos = 0
codigo = -1

print("=== CAIXA DO CINEMA ===")

while codigo != 0:

    print("\n1 - Inteira (R$ 40.00)")
    print("2 - Meia-entrada (R$ 20.00)")
    print("3 - Combo VIP (R$ 65.00)")
    print("0 - Encerrar caixa")

    try:
        codigo = int(input("Digite o código do ingresso: "))
    except ValueError:
        codigo = -1

    if codigo == 1 or codigo == 2 or codigo == 3:

        quantidade = 0

        while quantidade <= 0:
            try:
                quantidade = int(input("Quantidade de ingressos: "))

                if quantidade <= 0:
                    print("Digite uma quantidade maior que zero.")
            except ValueError:
                print("Digite um número inteiro válido.")

        if codigo == 1:
            valor = quantidade * 40
            total_inteira += quantidade

        elif codigo == 2:
            valor = quantidade * 20
            total_meia += quantidade

        else:
            valor = quantidade * 65
            total_vip += quantidade

            if quantidade >= 4:
                valor = valor * 0.90

        faturamento += valor
        total_ingressos += quantidade
        atendimentos += 1

        if valor > maior_atendimento:
            maior_atendimento = valor

        print(f"Total a pagar: R$ {valor:.2f}")

    elif codigo != 0:
        print("Código inválido. Digite novamente.")

if atendimentos == 0:
    print("Nenhum atendimento registrado.")

else:
    percentual_inteira = total_inteira / total_ingressos * 100
    percentual_meia = total_meia / total_ingressos * 100
    percentual_vip = total_vip / total_ingressos * 100

    print("\n=== FECHAMENTO DO CAIXA ===")
    print(f"Faturamento total: R$ {faturamento:.2f}")
    print(f"Total de ingressos vendidos: {total_ingressos}")
    print(f"Percentual Inteira: {percentual_inteira:.2f}%")
    print(f"Percentual Meia: {percentual_meia:.2f}%")
    print(f"Percentual VIP: {percentual_vip:.2f}%")
    print(f"Maior atendimento registrado: R$ {maior_atendimento:.2f}")