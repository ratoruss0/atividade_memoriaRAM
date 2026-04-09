#Gerenciador de espaço em disco

import psutil
print("=== Gerenciador de Espaço em Disco ===\n")
print(f"{'Partição':<15}{'Total (GB)':<12}{'Usado (GB)':<12}{'Livre (GB)':<12}{'% Usado':<10}")
print("-" * 60)
particoes = psutil.disk_partitions()

for p in particoes:
    try:
        uso = psutil.disk_usage(p.mountpoint)

        total = uso.total / (1024 ** 3)   # converter para GB
        usado = uso.used / (1024 ** 3)
        livre = uso.free / (1024 ** 3)
        porcentagem = uso.percent

        print(f"{p.mountpoint:<15}{total:<12.2f}{usado:<12.2f}{livre:<12.2f}{porcentagem:<10}%")

    except PermissionError:
        continue