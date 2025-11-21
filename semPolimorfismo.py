def folha_professor_dedicacao():
    try:
        nome = input("Nome do professor (Dedicação Exclusiva): ")
        salario_fixo = float(input("Salário fixo mensal: R$ "))

        inss = salario_fixo * 0.11
        salario_liquido = salario_fixo - inss

        print("\n--- FOLHA DE PAGAMENTO - DEDICAÇÃO EXCLUSIVA ---")
        print(f"Professor: {nome}")
        print(f"Salário Fixo: R$ {salario_fixo:.2f}")
        print(f"Desconto INSS (11%): R$ {inss:.2f}")
        print(f"Salário Líquido: R$ {salario_liquido:.2f}\n")

    except ValueError:
        print("Erro: digite valores numéricos válidos.\n")
    except Exception as erro:
        print(f"Erro inesperado: {erro}\n")


def folha_professor_pesquisador():
    try:
        nome = input("Nome do professor (Pesquisador): ")
        salario_base = float(input("Salário base: R$ "))
        bolsa_pesquisa = float(input("Valor da bolsa de pesquisa: R$ "))

        salario_bruto = salario_base + bolsa_pesquisa
        inss = salario_bruto * 0.11
        salario_liquido = salario_bruto - inss

        print("\n--- FOLHA DE PAGAMENTO - PROFESSOR PESQUISADOR ---")
        print(f"Professor: {nome}")
        print(f"Salário Base: R$ {salario_base:.2f}")
        print(f"Bolsa de Pesquisa: R$ {bolsa_pesquisa:.2f}")
        print(f"Salário Bruto: R$ {salario_bruto:.2f}")
        print(f"Desconto INSS (11%): R$ {inss:.2f}")
        print(f"Salário Líquido: R$ {salario_liquido:.2f}\n")

    except ValueError:
        print("Erro: digite valores numéricos válidos.\n")
    except Exception as erro:
        print(f"Erro inesperado: {erro}\n")


def folha_professor_horista():
    try:
        nome = input("Nome do professor (Horista): ")
        horas = float(input("Quantidade de horas trabalhadas: "))

        if horas > 160:
            print("Máximo permitido é 160 horas. Ajustando automaticamente.")
            horas = 160

        pagamento = horas * 85
        inss = pagamento * 0.11
        salario_liquido = pagamento - inss

        print("\n--- FOLHA DE PAGAMENTO - PROFESSOR HORISTA ---")
        print(f"Professor: {nome}")
        print(f"Horas Trabalhadas: {horas}")
        print(f"Pagamento Bruto (R$85/h): R$ {pagamento:.2f}")
        print(f"Desconto INSS (11%): R$ {inss:.2f}")
        print(f"Salário Líquido: R$ {salario_liquido:.2f}\n")

    except ValueError:
        print("Erro: digite valores numéricos válidos.\n")
    except Exception as erro:
        print(f"Erro inesperado: {erro}\n")


def menu():
    while True:
        print("\n===== FOLHA DE PAGAMENTO =====")
        print("1 - Professor Dedicação Exclusiva")
        print("2 - Professor Pesquisador")
        print("3 - Professor Horista")
        print("0 - Sair")

        try:
            opcao = int(input("Escolha uma opção: "))

            if opcao == 1:
                folha_professor_dedicacao()
            elif opcao == 2:
                folha_professor_pesquisador()
            elif opcao == 3:
                folha_professor_horista()
            elif opcao == 0:
                print("Encerrando o sistema...")
                break
            else:
                print("Opção inválida. Tente novamente.\n")

        except ValueError:
            print("Erro: digite apenas números inteiros.\n")


menu()
