import psutil
import sqlite3
import time
from datetime import datetime
import matplotlib.pyplot as plt


# CRIAÇÃO DO BANCO DE DADOS

def criar_tabela():
    conn = sqlite3.connect('monitoramento.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS metricas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cpu REAL,
            memoria REAL,
            disco REAL,
            rede REAL,
            data_hora TEXT
        )
    ''')
    conn.commit()
    conn.close()


#  COLETA DAS MÉTRICAS

def coletar_metricas():
    cpu = psutil.cpu_percent(interval=1)
    memoria = psutil.virtual_memory().percent
    disco = psutil.disk_usage('/').percent
    net_io = psutil.net_io_counters()
    rede = (net_io.bytes_sent + net_io.bytes_recv) / (1024 * 1024)  # MBs totais de tráfego
    return cpu, memoria, disco, rede


# FUNÇÃO PARA SALVAR TODOS OS REGISTROS NO BANCO DE DADOS

def salvar_metricas(cpu, memoria, disco, rede):
    conn = sqlite3.connect('monitoramento.db')
    cursor = conn.cursor()
    data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute('''
        INSERT INTO metricas (cpu, memoria, disco, rede, data_hora)
        VALUES (?, ?, ?, ?, ?)
    ''', (cpu, memoria, disco, rede, data_hora))
    conn.commit()
    conn.close()


# MONITORAMENTO CONTÍNUO

def iniciar_monitoramento(duracao_segundos=60, intervalo=5):
    criar_tabela()
    print("🔍 Iniciando monitoramento de hardware...")
    print(f"Duração: {duracao_segundos}s | Intervalo de coleta: {intervalo}s\n")

    inicio = time.time()
    while time.time() - inicio < duracao_segundos:
        cpu, memoria, disco, rede = coletar_metricas()
        salvar_metricas(cpu, memoria, disco, rede)
        print(f"[{datetime.now().strftime('%H:%M:%S')}] CPU={cpu}% | Memória={memoria}% | Disco={disco}% | Rede={round(rede, 2)} MB")
        time.sleep(intervalo)

    print("\n✅ Coleta finalizada! Dados salvos no banco 'monitoramento.db'.")


# VISUALIZAÇÃO DOS DADOS

def exibir_graficos():
    conn = sqlite3.connect('monitoramento.db')
    cursor = conn.cursor()
    cursor.execute("SELECT data_hora, cpu, memoria, disco FROM metricas")
    dados = cursor.fetchall()
    conn.close()

    if not dados:
        print("⚠️ Nenhum dado encontrado no banco. Execute o monitoramento primeiro.")
        return

    datas = [x[0] for x in dados]
    cpu = [x[1] for x in dados]
    memoria = [x[2] for x in dados]
    disco = [x[3] for x in dados]

    plt.figure(figsize=(10,5))
    plt.plot(datas, cpu, label='CPU (%)')
    plt.plot(datas, memoria, label='Memória (%)')
    plt.plot(datas, disco, label='Disco (%)')
    plt.xticks(rotation=45)
    plt.legend()
    plt.title('Monitoramento de Desempenho do Hardware')
    plt.xlabel('Data/Hora')
    plt.ylabel('Uso (%)')
    plt.tight_layout()
    plt.show()

# EXECUÇÃO PRINCIPAL DO PROGRAMA

if __name__ == "__main__":
    # 1️⃣ Executa o monitoramento (por padrão: 60 segundos)
    iniciar_monitoramento(duracao_segundos=60, intervalo=5)

    # 2️⃣ Depois mostra os gráficos
    exibir_graficos()
