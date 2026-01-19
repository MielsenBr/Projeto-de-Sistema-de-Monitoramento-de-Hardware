# banco_dados.py
import sqlite3
from datetime import datetime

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
