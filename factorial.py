def factorial(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("El valor debe ser un entero")

    if n < 0:
        raise ValueError("El valor no puede ser negativo")

    result = 1

    for i in range(2, n + 1):
        result *= i

    return result