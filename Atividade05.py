# Monitor de tráfego de rede
import psutil
import time
print("=== Monitor de Tráfego de Rede ===\n")
dados_antigos = psutil.net_io_counters()

while True:
    time.sleep(1)
    dados_novos = psutil.net_io_counters()

    bytes_recebidos = dados_novos.bytes_recv - dados_antigos.bytes_recv
    bytes_enviados = dados_novos.bytes_sent - dados_antigos.bytes_sent

    download = bytes_recebidos / 1024
    upload = bytes_enviados / 1024

    print(f"Download: {download:.2f} KB/s | Upload: {upload:.2f} KB/s")
    dados_antigos = dados_novos