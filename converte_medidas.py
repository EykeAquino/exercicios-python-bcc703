METROS_PARA_PES = 3.28084
METROS_PARA_JARDAS = 1.09361


def converteMedidas(metros: float) -> tuple[float, float]:
    pes = metros * METROS_PARA_PES
    jardas = metros * METROS_PARA_JARDAS
    return pes, jardas


def main() -> None:
    while True:
        try:
            num_rotas = int(input("Quantas rotas deseja converter? "))
            if num_rotas > 0:
                break
            print("Erro: informe um número positivo de rotas.")
        except ValueError:
            print("Erro: digite um número inteiro válido.")

    print("\n--- Conversão em Lote ---")
    for i in range(1, num_rotas + 1):
        while True:
            try:
                metros = float(input(f"Distância da rota {i} (em metros): "))
                if metros >= 0:
                    break
                print("Erro: a distância não pode ser negativa.")
            except ValueError:
                print("Erro: digite um número válido.")

        pes, jardas = converteMedidas(metros)
        print(f"Rota {i}: {metros:.2f} m = {pes:.2f} pés | {jardas:.2f} jardas\n")


if __name__ == "__main__":
    main()