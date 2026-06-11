def get_mili_total(tempo):
    minuto, segundo, mili = map(int, tempo.replace(":", " ").replace(".", " ").split())
    return minuto * 60 * 1000 + segundo * 1000 + mili


def mili_to_time(mili):
    format = ""
    format += f"{mili // 60 * 1000}."
    mili %= 60 * 1000

    format += f"{mili // 1000}."
    mili %= 1000

    format += f"{mili:3}"

    return format


a, b, c = map(int, input().split())

tempo = "1:52.000"

mili = get_mili_total(tempo)

print(mili_to_time(mili))
