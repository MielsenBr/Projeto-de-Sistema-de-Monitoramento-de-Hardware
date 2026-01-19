# main.py
import time
from coleta_metricas import coletar_metricas
from banco_dados import criar_tabela, salvar_metricas

# Cria o banco e a tabela, se ainda não existirem
criar_tabela()

print("Iniciando monitoramento de hardware...\n")

while True:
    cpu, memoria, disco, rede = coletar_metricas()
    salvar_metricas(cpu, memoria, disco, rede)
    print(f"Dados salvos: CPU={cpu}% | RAM={memoria}% | Disco={disco}% | Rede={rede}")
    time.sleep(5)  # coleta a cada 5 segundos
