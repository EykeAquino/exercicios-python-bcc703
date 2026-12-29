def ler_notas() -> list[float]:
    while True:
        try:
            qtd = int(input("Quantidade de alunos: "))
            if qtd > 0:
                break
            print("Erro: informe pelo menos 1 aluno.")
        except ValueError:
            print("Erro: digite um número inteiro válido.")

    notas = []
    for i in range(qtd):
        while True:
            try:
                nota = float(input(f"Nota do aluno {i + 1}: "))
                if 0 <= nota <= 10:
                    notas.append(nota)
                    break
                print("Erro: a nota deve estar entre 0 e 10.")
            except ValueError:
                print("Erro: digite um número válido.")
    return notas


def classificar_alunos(notas: list[float], nota_minima: float) -> tuple[list[str], int]:
    situacoes = []
    em_recuperacao = 0

    for nota in notas:
        if nota < nota_minima:
            situacoes.append("Recuperação")
            em_recuperacao += 1
        else:
            situacoes.append("Férias")

    return situacoes, em_recuperacao


def main() -> None:
    notas = ler_notas()
    nota_minima = float(input("Nota mínima para aprovação: "))

    situacoes, total_recuperacao = classificar_alunos(notas, nota_minima)

    print("\n--- Resultado Final ---")
    for i, (nota, situacao) in enumerate(zip(notas, situacoes), start=1):
        print(f"Aluno {i}: {nota:.2f} - {situacao}")

    print(f"\nTotal de alunos em Recuperação: {total_recuperacao}")


if __name__ == "__main__":
    main()