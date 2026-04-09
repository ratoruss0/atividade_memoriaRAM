# Monitor de desempenho da CPU
import psutil

print("=== Monitor de CPU ===")
print("Pressione Ctrl+C para parar\n")

while True:
    cpu_total = psutil.cpu_percent(interval=1)

    cpu_por_nucleo = psutil.cpu_percent(interval=0, percpu=True)

    print(f"CPU Total: {cpu_total}%")
    
    for i, uso in enumerate(cpu_por_nucleo):
        print(f"Núcleo {i}: {uso}%", end=" | ")

    print("\n" + "-"*40)