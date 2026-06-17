_ = int(input())
N = int(input())

placar = {}
for _ in range(N):
    time1, gols1, _, time2, gols2 = input().split()
    gols1 = int(gols1)
    gols2 = int(gols1)

    saldo1 = gols1 - gols2
    saldo2 = gols2 - gols1

    placar.setdefault(time1, {"saldo": 0, "pontos": 0, "vitorias": 0})
    placar.setdefault(time2, {"saldo": 0, "pontos": 0, "vitorias": 0})

    if gols1 > gols2:
        placar[time1]["vitorias"] += 1
        placar[time1]["pontos"] += 3

        placar[time1]["saldo"] += saldo1
        placar[time2]["saldo"] += saldo2
    elif gols1 < gols2:
        placar[time2]["vitorias"] += 1
        placar[time2]["pontos"] += 3

        placar[time1]["saldo"] += saldo1
        placar[time2]["saldo"] += saldo2
    else:
        placar[time1]["pontos"] += 1
        placar[time2]["pontos"] += 1

        placar[time1]["saldo"] += saldo1
        placar[time2]["saldo"] += saldo2

# -- Saída ----------------------------------------


def deve_trocar(placar_atual, placar_anterior):
    trocar = False
    if placar_atual["pontos"] == placar_anterior["pontos"]:
        if placar_atual["vitorias"] == placar_anterior["vitorias"]:
            if placar_atual["saldo"] > placar_anterior["saldo"]:
                trocar = True
        elif placar_atual["vitorias"] > placar_anterior["vitorias"]:
            trocar = True
    elif placar_atual["pontos"] > placar_anterior["pontos"]:
        trocar = True

    return trocar


ordem = [k for k in placar.keys()]

for i in range(1, len(ordem)):
    j = i - 1

    atual = ordem[i]

    while j >= 0 and deve_trocar(placar[(ordem[j])], placar[atual]) == True:
        ordem[j + 1] = ordem[j]
        j -= 1
    ordem[j + 1] = atual

for key in ordem:
    vitorias = placar[key]["vitorias"]
    pontos = placar[key]["pontos"]
    saldo = placar[key]["saldo"]
    print(f"{key} {vitorias} {pontos} {saldo}")
