import psutil
import time
from datetime import datetime

def coletar_metricas():
    """Retorna um dicionário com métricas do sistema."""
    metricas = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu_percent": psutil.cpu_percent(interval=1),
        "memoria_percent": psutil.virtual_memory().percent,
        "disco_percent": psutil.disk_usage('/').percent,
        "bytes_enviados": psutil.net_io_counters().bytes_sent,
        "bytes_recebidos": psutil.net_io_counters().bytes_recv
    }
    return metricas

# Exemplo de execução
if __name__ == "__main__":
    while True:
        dados = coletar_metricas()
        print(dados)
        time.sleep(5)
