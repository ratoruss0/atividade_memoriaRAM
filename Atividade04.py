# Alerta de pouco espaço em disco

import psutil
limite = float(input("Digite o limite mínimo de espaço livre (%): "))
print("\n=== Partições com pouco espaço ===\n")
particoes = psutil.disk_partitions()

for p in particoes:
    try:
        uso = psutil.disk_usage(p.mountpoint)
        total = uso.total / (1024 ** 3)   # GB
        livre = uso.free / (1024 ** 3)    # GB
        livre_percent = (uso.free / uso.total) * 100

        if livre_percent < limite:
            print("ALERTA: Pouco espaço em disco!")
            print(f"Partição: {p.mountpoint}")
            print(f"Total: {total:.2f} GB")
            print(f"Livre: {livre:.2f} GB ({livre_percent:.2f}%)")
            print("-" * 30)

    except PermissionError:
        continue