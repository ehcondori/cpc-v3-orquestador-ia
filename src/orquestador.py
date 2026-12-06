def dividir_en_lotes(codigos, tamano=5):
    return [codigos[i:i + tamano] for i in range(0, len(codigos), tamano)]


if __name__ == "__main__":
    muestra = ["01111", "01112", "01121", "01122", "01131"]
    print("Lotes:", dividir_en_lotes(muestra, tamano=2))
