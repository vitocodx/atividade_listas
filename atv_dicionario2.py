principal = {}
backup = {}

while True:
    chave = input("Digite a chave (ou 0 para encerrar): ")

    if chave == "0":
        break

    dado = input("Digite o dado: ")

    principal[chave] = dado

    backup[chave] = dado

    if len(principal) == 5:
        print("\nDicionário principal cheio:")
        print(principal)

        principal.clear()

print("\nDicionário de backup:")
print(backup)

print("\nDados restantes no principal:")
print(principal)