# FIX:
# 1. Eu não considero o **critério** de desempate.
#   Será que eu uso uma tuple com o dict?
# 2. Eu não estou ordenando a ordem na saída. Ele está correta por coincidência.
#   Qual é o jeito pythônico de fazer isso?


def tempo_to_mili_total(tempo: str) -> int:
    minuto, segundo, mili = map(int, tempo.replace(":", " ").replace(".", " ").split())
    return minuto * 60 * 1000 + segundo * 1000 + mili


def mili_to_time(total: int) -> str:
    minuto = total // (60 * 1000)
    total %= 60 * 1000

    segundo = total // 1000
    total %= 1000

    mili = total

    return f"{minuto}:{segundo:02}.{mili:03}"


nomes: dict[str, str] = {}
classificacao: dict[str, dict[int, int]] = {}

# -- Entrada ------------------------------

a, b, c = map(int, input().split())

for _ in range(a):
    nome = input().title()

    apelido = nome[:3].upper()
    nomes[apelido] = nome
    classificacao[apelido] = {}

for i in range(b):
    apelido, tempo = input().split()

    total = tempo_to_mili_total(tempo)
    classificacao[apelido][i] = total


for _ in range(c):
    apelido, tempo = input().split()

    invalido = tempo_to_mili_total(tempo)
    for n, volta_tempo in classificacao[apelido].items():
        if volta_tempo == invalido:
            del classificacao[apelido][n]
            break

# -- Saída ------------------------------

ordem = [apelido for apelido in classificacao.keys()]

for apelido, tempos in classificacao.items():
    menor = min(tempo for tempo in tempos.values())
    print(f"{nomes[apelido]} {mili_to_time(menor)}")


# TODO: Falta aplicar o critério de desempate
