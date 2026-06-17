P = map(int, input().split())

N = int(input())

T = []
for _ in range(0, N):
    T.append(map(int, input().split()))


M = int(input())

percentuais_minimos = []
for _ in range(0, M):
    percentuais_minimos.append(int(input()))

# -- Saída ----------------------------------------

# NOTE: Não dá para resolver! Os critérios de sememlhança entre a ser usado não está claro. Não pode ser pela quantidade total de jujubas do mesmo tipo ou pela ordem em que elas aparecem no pacote.
