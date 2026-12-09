def calcular_promedio(numeros):
    if not numeros:
        raise ValueError("La lista no puede estar vacia")
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    print(calcular_promedio([10, 20, 30]))
