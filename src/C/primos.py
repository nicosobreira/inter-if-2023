N = int(input())

if N >= 2:
    primos = [2]

    for i in range(
        2, N + 1
    ):  # Temos que adicionar 1 por que o `range` é não inclusivo no final
        eh_primo = True
        for index in range(0, len(primos)):
            if i % primos[index] == 0:
                eh_primo = False
                break

        if eh_primo:
            primos.append(i)

    print(*primos)
