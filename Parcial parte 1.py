def invertir_array(array):
    return array[::-1]

if __name__ == "__main__":
    n = int(input("Ingrese la cantidad de elementos del array: "))
    original = []

    for i in range(n):
        valor = input(f"Ingrese el valor #{i + 1}: ")
        original.append(valor)

    invertido = invertir_array(original)

    print("\nArray original:", original)
    print("Array invertido:", invertido)
    