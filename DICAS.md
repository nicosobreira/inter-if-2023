# Truques

## `sort`

``` python
entrada = input().split()

# entrada.sort(key=lambda string: len(string), reverse=True)
entrada.sort(key=len, reverse=True)

print(*entrada)
```

## Binary Search

Usamos do `bisect_left` por que o `arr` **deve estar em ordem crescente**.

``` python
from bisect import bisect_left


def binary_search(arr, target):
    index = bisect_left(arr, target)

    if index < len(arr) and arr[index] == target:
        return index
    return -1
```

## Quando a entrada acaba em EOF

Não faça:

``` python
while True:
    try:
        formatada = input()
    except EOFError:
        break

    print(formatada)
```

Mas sim:

``` python
import sys

for linha in sys.stdin:
    formatada = linha.replace("\n", "").replace("\r", "")

    print(formatada)
```

## `zip`

``` python
um = "ab"
dois = "cd"

inverso = [a + b for a, b in zip(um, dois)]

print("".join(inverso))
```

> Resultado: `acbd`

## `sum`

``` python
lista = [1, 2, 3, 4]

total = sum(e for e in lista)
```

> Resultado: `10`

## print de lista em espaço

``` python
lista = [1, 2, 3, 4]

print(*lista)
```

> Resultado: `1 2 3 4`

## `max` e `min` com `key`

``` python
conta = {
    "Amanda": 12,
    "Pedro": 2,
    "Carlos": 100,
}

print(max(conta, key = lambda k: conta[k]))
```

> Resultado: `Carlos`

``` python
palavras = ["boi", "ornitorrinco", "gato"]

maior_palavra = max(palavras, key=len)

print(maior_palavra)
```

> Resultado: `ornitorrinco`

## `any` e `all`

``` python
numeros = [5, 10, 20, -3, 8, 15]

if all(n >= 0 for n in numeros):
    print("Dados válidos")

if any(n < 0 for n in numeros):
    print("Dados Inválidos")
```

> Resultado: `Dados Inválidos`

## `input` e `round`

Quando trabalhar com dinheiro ou tempo.

``` python
entrada = int(round(float(input()) * 100))
```

``` python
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
```
