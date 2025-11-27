import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# === 1. Dataset ===
data = {
    'Nama': ['Ali', 'Budi', 'Cici', 'Doni', 'Eka'],
    'Nilai': [85, 70, 90, 65, 75],
    'Jam_Belajar': [5, 3, 7, 2, 4]
}

df = pd.DataFrame(data)

# === 2. Menampilkan data ===
print("=== DATASET ===")
print(df, "\n")

# === 3. Fitur dan Target ===
X = df[['Jam_Belajar']]   # fitur (input)
y = df['Nilai']           # target (output)

# === 4. Membuat dan melatih model ===
model = LinearRegression()
model.fit(X, y)

# === 5. Menampilkan hasil model ===
print("=== MODEL STATISTIK ===")
print(f"Intercept (b0): {model.intercept_:.2f}")
print(f"Koefisien (b1): {model.coef_[0]:.2f}")
print(f"Persamaan regresi: Nilai = {model.intercept_:.2f} + {model.coef_[0]:.2f} * Jam_Belajar\n")

# === 6. Input interaktif dengan validasi ===
while True:
    try:
        jam = float(input("Masukkan jam belajar: "))
        if jam < 0:
            print("Jam belajar tidak boleh negatif!")
            continue
        break
    except ValueError:
        print("Input tidak valid. Harus berupa angka.")

# === 7. Prediksi ===
prediksi = model.predict([[jam]])[0]

# === 8. Logika batas nilai ===
if prediksi > 100:
    prediksi = 100
elif prediksi < 0:
    prediksi = 0

print(f"\nPrediksi nilai untuk {jam} jam belajar: {prediksi:.2f}")

# === 9. Visualisasi data & garis regresi ===
plt.scatter(df['Jam_Belajar'], df['Nilai'], color='blue', label='Data Asli')
plt.plot(df['Jam_Belajar'], model.predict(X), color='red', label='Garis Regresi')
plt.scatter([jam], [prediksi], color='green', label='Prediksi')
plt.title("Hubungan Jam Belajar dan Nilai Ujian")
plt.xlabel("Jam Belajar")
plt.ylabel("Nilai")
plt.legend()
plt.grid(True)
plt.show()
