#Latihan
#calculator sederhana
#import math
#print(5*"="+"SELAMAT DATANG"+5*"="+"\n")

#print("""Masukan pilihan mu
#         1> Luas segitiga 
#         2> Luas Persegi Panjang
#         3> Luas Lingkaran
#      """)
#input_pilihan = int(input("pilih 1-3: "))

#def segitiga():
#    input_alas = float(input("masukan alas: "))
#    input_tinggi = float(input("masukan tinggi: "))
#    hasil = 1/2 * input_alas * input_tinggi
#    print(f"Hasil Nya adalah: {hasil:,}")

#def persegiPanjang():
#    panjang_persegi = float(input("Masukan panjang persegi: "))
#    lebar_persegi = float(input("Masukan lebar Persegi: "))
#    hasil = panjang_persegi * lebar_persegi
#    print(f"HASIL NYA ADALAH {hasil:,}")
    
#def luasLingkaran():
#    r = float(input("Masukan radius nya: "))
#    hitung = math.pi * (r**2)
#    print(f"Hasil nya adalah {hitung}")

#if input_pilihan == 1:
#    segitiga()
#elif input_pilihan == 2:
#    persegiPanjang()
#elif input_pilihan == 3:
#    luasLingkaran()

#data_user = input("Masukan nama kamu: ")
#angka_user = int(input("Masukan "))

# LOOPING
#pengulangan_user = int(input("masukan pengulangan kamu: "))
#
#for i  in range(1,pengulangan_user):
#    print(f"i mengulang selama -> {i}")
#
#ulang_1 = "Ali anak yang sukses!"
#for sukses in ulang_1:
#    print(sukses)
#
## WHILE LOOP

#angka = 0
#tittle = 5*"=" + "MELAJU".center(20, "=") + 5*"="

#print(tittle)
#
#while angka < 5:
#    angka += 1
#    print(f"Angka ini bertujuan untuk -> {angka}")
#    print("ali jenius")
#print("program selesai")

#angka_cinta = 0

#print(f"Kami memiliki angka {angka_cinta}")

#while angka_cinta < 5:
#    angka_cinta += 1
#    print(f"angka sekarang menjadi {angka_cinta}")
#    if angka_cinta == 3:
#        print("ASALOLELO")
#        continue
#    print("YAY")
#print("done")

angka_cinta = 0

print(f"Kami memiliki angka {angka_cinta}")
hitung_Perulangan = int(input("Masukan angka yang kamu ingin ulang: "))

while True:
    angka_cinta += 1
    print(f"angka sekarang menjadi {angka_cinta}")
    if angka_cinta == hitung_Perulangan:
        print("ASALOLELO")
        #break / continue 
        break
    print("YAY")
print("done")