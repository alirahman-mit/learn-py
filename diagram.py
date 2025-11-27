import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import numpy as np

# === 1. Dataset ===
data = {
    'Nama': ['Ali', 'Budi', 'Cici', 'Doni', 'Eka','judi'],
    'Nilai': [85, 70, 90, 65, 75, 90],
    'Jam_Belajar': [5, 3, 7, 2, 4, 8]
}
df = pd.DataFrame(data)

# === 2. Fitur dan target ===
X = df[['Jam_Belajar']]
y = df['Nilai']

# === 3. Melatih model ===
model = LinearRegression()
model.fit(X, y)

# === 4. Prediksi garis regresi ===
x_range = np.linspace(df['Jam_Belajar'].min(), df['Jam_Belajar'].max(), 100).reshape(-1, 1)
y_pred_line = model.predict(x_range)

# === 5. Visualisasi ===
plt.figure(figsize=(8, 6))
plt.scatter(df['Jam_Belajar'], df['Nilai'], color='blue', label='Data Asli', s=80)
plt.plot(x_range, y_pred_line, color='red', linewidth=2, label='Garis Regresi')
plt.title('Hubungan Jam Belajar dengan Nilai Ujian')
plt.xlabel('Jam Belajar')
plt.ylabel('Nilai Ujian')
plt.legend()
plt.grid(True)
plt.show()
