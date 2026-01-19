# visualizacao.py
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect('monitoramento.db')
cursor = conn.cursor()

cursor.execute("SELECT data_hora, cpu, memoria, disco FROM metricas")
dados = cursor.fetchall()
conn.close()

datas = [x[0] for x in dados]
cpu = [x[1] for x in dados]
memoria = [x[2] for x in dados]
disco = [x[3] for x in dados]

plt.figure(figsize=(10,5))
plt.plot(datas, cpu, label='CPU %')
plt.plot(datas, memoria, label='Memória %')
plt.plot(datas, disco, label='Disco %')
plt.xticks(rotation=45)
plt.legend()
plt.title('Monitoramento de Desempenho do Hardware')
plt.xlabel('Data/Hora')
plt.ylabel('Uso (%)')
plt.tight_layout()
plt.show()
