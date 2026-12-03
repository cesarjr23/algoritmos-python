print("=== MONITORAMENTO DE VIBRAÇÃO ===")

minutos = 0

while minutos <= 0:
    try:
        minutos = int(input("Quantos minutos deseja monitorar? "))

        if minutos <= 0:
            print("Digite um valor maior que zero.")
    except ValueError:
        print("Digite um numero inteiro valido.")

total_perigo = 0
consecutivos = 0
maior_sequencia = 0
alertas = 0
soma_vibracoes = 0

for minuto in range(1, minutos + 1):

    vibracao = 0

    while vibracao < 1 or vibracao > 10:
        try:
            vibracao = int(input(f"Vibração no minuto {minuto}: "))

            if vibracao < 1 or vibracao > 10:
                print("Digite um valor entre 1 e 10.")
        except ValueError:
            print("Digite um número inteiro válido.")

    soma_vibracoes += vibracao

    if vibracao >= 8:
        total_perigo += 1
        consecutivos += 1

        if consecutivos > maior_sequencia:
            maior_sequencia = consecutivos

        if consecutivos == 3:
            alertas += 1

    else:
        consecutivos = 0

media = soma_vibracoes / minutos

print("\n=== RESULTADO DO MONITORAMENTO ===")
print(f"Total de minutos em zona de perigo: {total_perigo}")
print(f"Maior sequencia consecutiva em zona de perigo: {maior_sequencia}")
print(f"Alertas de falha grave disparados: {alertas}")
print(f"Média geral de vibracao: {media:.2f}")