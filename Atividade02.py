# Monitor de uso de memória RAM com alerta

import psutil
import time

limite = float(input("Digite o limite de uso da RAM (%): "))
print("\nMonitorando uso de memória... (pressione Ctrl+C para parar)\n")

try:
    while True:
        memoria = psutil.virtual_memory()

        total = memoria.total / (1024 ** 2)   # MB
        usada = memoria.used / (1024 ** 2)    # MB
        uso_percentual = memoria.percent

        print("=== Monitor de Memória RAM ===")
        print(f"Memória Total : {total:.2f} MB")
        print(f"Memória Usada : {usada:.2f} MB")
        print(f"Uso de RAM    : {uso_percentual:.2f}%")

        if uso_percentual > limite:
            print("⚠ ALERTA: Uso de memória acima do limite definido!")

        print("-" * 35)

        time.sleep(2)

except KeyboardInterrupt:
    print("\nPrograma encerrado pelo usuário.")