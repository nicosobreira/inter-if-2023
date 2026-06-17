_ = int(input())
N = int(input())

placar = {}
for _ in range(N):
    time1, gols1, _, gols2, time2 = input().split()
    gols1 = int(gols1)
    gols2 = int(gols2)

    saldo1 = gols1 - gols2
    saldo2 = gols2 - gols1

    placar.setdefault(time1, {"pontos": 0, "vitorias": 0, "saldo": 0})
    placar.setdefault(time2, {"pontos": 0, "vitorias": 0, "saldo": 0})

    if gols1 > gols2:
        placar[time1]["pontos"] += 3
        placar[time1]["vitorias"] += 1
    elif gols1 < gols2:
        placar[time2]["pontos"] += 3
        placar[time2]["vitorias"] += 1
    else:
        placar[time1]["pontos"] += 1
        placar[time2]["pontos"] += 1

    placar[time1]["saldo"] += saldo1
    placar[time2]["saldo"] += saldo2

# -- Saída ----------------------------------------

ordem = sorted(
    [k for k in placar.keys()],
    key=lambda k: (placar[k]["pontos"], placar[k]["vitorias"], placar[k]["saldo"]),
    reverse=True,
)

for key in ordem:
    pontos = placar[key]["pontos"]
    vitorias = placar[key]["vitorias"]
    saldo = placar[key]["saldo"]
    print(f"{key} {pontos} {vitorias} {saldo}")
