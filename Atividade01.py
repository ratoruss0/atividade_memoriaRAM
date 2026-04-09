#Atividade01: Monitor simples de memória RAM
#Professor: Felipe
#Aluna: Eduarda Zahara
#Curso: CST em Análise e Desenvolvimento de Sistemas

import psutil
import time

while True:
    memoria = psutil.virtual_memory()

    total = memoria.total / (1024 ** 2)
    usada = memoria.used / (1024 ** 2)
    livre = memoria.available / (1024 ** 2)
    porcentagem_livre = memoria.available / memoria.total * 100

    print("\n=== Monitor de Memória RAM ===")
    print(f"Memória Total : {total:.2f} MB")
    print(f"Memória Usada : {usada:.2f} MB")
    print(f"Memória Livre : {livre:.2f} MB ({porcentagem_livre:.2f}%)")

    time.sleep(2)