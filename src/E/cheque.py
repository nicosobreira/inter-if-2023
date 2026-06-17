N = int(input())

notas_valores = sorted([int(input()) for _ in range(N)], reverse=True)

V = int(input())

notas = 0

for valor in notas_valores:
    notas += V // valor
    V %= valor

print(notas)
