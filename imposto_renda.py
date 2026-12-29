def ler_salario_positivo() -> float:
    while True:
        try:
            salario = float(input("Digite o salário bruto (R$): "))
            if salario > 0:
                return salario
            print("Erro: o salário deve ser maior que zero.")
        except ValueError:
            print("Erro: digite um número válido.")


def impostoRenda(salario: float) -> tuple[float, float, float]:
    if salario <= 1500.0:
        aliquota = 0.0
    elif salario <= 2500.0:
        aliquota = 0.05
    elif salario <= 4500.0:
        aliquota = 0.10
    else:
        aliquota = 0.20

    desconto = salario * aliquota
    salario_liquido = salario - desconto
    return aliquota, desconto, salario_liquido


def main() -> None:
    salario = ler_salario_positivo()
    aliquota, desconto, salario_liquido = impostoRenda(salario)

    print("\n--- Resumo do Cálculo ---")
    print(f"Salário Bruto:   R$ {salario:.2f}")
    print(f"Alíquota:        {aliquota * 100:.0f}%")
    print(f"Desconto IR:     R$ {desconto:.2f}")
    print(f"Salário Líquido: R$ {salario_liquido:.2f}")


if __name__ == "__main__":
    main()