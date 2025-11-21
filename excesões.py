print("=== Divisão de dois números ===")

try:
    x = int(input("Informe o penúltimo número do seu celular: "))
    y = int(input("Informe o último dígito do seu celular: "))

    r = x / y

    print("O resultado da divisão é", r)

except ValueError:
    print("Erro: você deve digitar apenas números inteiros.")

except ZeroDivisionError:
    print("Erro: não é possível dividir por zero.")

except Exception as e:
    print("Ocorreu um erro inesperado:", e)
