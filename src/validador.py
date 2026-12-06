SECCIONES = ("Explicacion:", "Exclusiones:", "Productos y acepciones:")


def tiene_secciones_completas(texto):
    return all(sec in texto for sec in SECCIONES)


if __name__ == "__main__":
    texto_prueba = "Explicacion: Cultivo.\nExclusiones: Ninguna.\nProductos y acepciones: Maiz."
    print("Valido:", tiene_secciones_completas(texto_prueba))
