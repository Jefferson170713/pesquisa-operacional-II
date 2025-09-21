#%%
import pandas as pd

items = ['Kit de Primeiros Socorros','Purificador portátil', 'Corda 30m',
        'Barraca 2p', 'Saco de dormir', 'Fogareiro', 'Panelas leve',
        'Àgua 5 L', 'Comida Liofilizada', 'Power Banck Solar',
        'Lanterna', 'Jaqueta térmica', 'GPS', 'Bota reserva',
        'Câmera', 'Kit de ferramentas', 'luvas',
    ]
peso_kg = [3, 7, 5, 12, 6, 4, 3, 5, 4, 2, 1, 4, 2, 5, 3, 6, 2]

valor_ultilidade = [22, 55, 35, 95, 50, 40, 28, 30, 45, 26, 14, 36, 24, 33, 22, 44]

df = pd.DataFrame()
