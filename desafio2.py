CATALOGO = {
    "1": ("Camiseta", 49.90),
    "2": ("Tênis", 199.90),
    "3": ("Boné", 39.90),
    "4": ("Mochila", 129.90),
}

DESCONTO_MINIMO = 200.00
PERCENTUAL_DESCONTO = 0.10


def exibir_catalogo():
    print("\n===== CATÁLOGO DE PRODUTOS =====")
    for codigo, (nome, preco) in CATALOGO.items():
        print(f"{codigo}) {nome} - R$ {preco:.2f}")
    print("0) Finalizar compra")


def calcular_total(itens_escolhidos):
    total = 0.0
    for _, preco in itens_escolhidos:
        total += preco
    return total


def aplicar_desconto(total):
    if total > DESCONTO_MINIMO:
        valor_desconto = total * PERCENTUAL_DESCONTO
        total_com_desconto = total - valor_desconto
        return total_com_desconto, valor_desconto
    else:
        return total, 0.0


def exibir_resumo(itens_escolhidos, total_final, valor_desconto):
    print("\n===== RESUMO DA COMPRA =====")

    if not itens_escolhidos:
        print("Nenhum item foi escolhido.")
        return

    for nome, preco in itens_escolhidos:
        print(f"- {nome}: R$ {preco:.2f}")

    subtotal = calcular_total(itens_escolhidos)
    print(f"\nSubtotal: R$ {subtotal:.2f}")

    if valor_desconto > 0:
        print(f"Desconto aplicado (10%): -R$ {valor_desconto:.2f}")

    print(f"Total a pagar: R$ {total_final:.2f}")


def main():
    itens_escolhidos = []
    opcao = ""

    while opcao != "0":
        exibir_catalogo()
        opcao = input("\nEscolha o código do produto (ou 0 para finalizar): ")

        if opcao == "0":
            print("\nFinalizando compra...")

        elif opcao in CATALOGO:
            nome, preco = CATALOGO[opcao]
            itens_escolhidos.append((nome, preco))
            print(f"\n'{nome}' adicionado ao carrinho!")

        else:
            print("\nOpção inválida. Tente novamente.")

    total = calcular_total(itens_escolhidos)
    total_final, valor_desconto = aplicar_desconto(total)
    exibir_resumo(itens_escolhidos, total_final, valor_desconto)


if __name__ == "__main__":
    main()