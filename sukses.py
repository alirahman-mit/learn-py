##format string
#input_orang = input("masukan nama orang: ")
#umur = int(input("masukan umur kalian: "))
#print(f"halo {input_orang}, selamat datang di jakarta")
#print(f"umur anda adalah { umur } tahun")#fotmat angka

##boolean
#d ='ali'
#d11 = input_orang.startswith(d)
#print(f"apakah {input_orang} itu benar? {d11}")

##bilangan bulat
#input_angka = int(input("masukan angka: "))
#print(f"angka yang anda masukan dalam bilangan bulat adalah {input_angka:,}")

##bilangan desimal
#decimal = float(input("masukan angak desimal: "))
#print(f"angka decimal 2 angka di belakang koma adalah {decimal:.2f}")

##menampilkan leading zero
#angka = 2005.54321
#format_str = f"angka dengan leading zero adalah {angka:09.3f}"
#print(format_str)
##0 = mengisi dengan 0
##3 = jumlah angka keseluruhan

##menampilkan tanda plus dan minus
#inputan = float(input("masukan nilai angka nya: "))
#print(f"angka yang anda masukan adalah {inputan:+.2f}")

#inputanINT = int(input("masukan nilai angka nya: "))
#print(f"angka yang anda masukan adalah {inputanINT:+,d}")

# memformat persen
#inputpersen = float(input("masukan nilai persennya: "))
#print(f"nilai persen nya adalah {inputpersen: .2%}")

#formater = int(input("masukan angka: "))
##biner
#print(f"angka biner: {bin(formater)}")
##octal
#print(f"angka biner: {oct(formater)}")
##HEX
#print(f"angka biner: {hex(formater)}")

#width and multiline

##datanya
#data_nama ="ali rahman"
#data_umur = 19
#data_tinggi = 173.5
#data_nomor_sepatu = "43"

##string
#judul = 5*"==" + "HASIL NYA" + 5*"=="
#print(judul.center(50))
#print(f"nama anda {data_nama} umur {data_umur} tinggi badan {data_tinggi} " + 
#      f"dan nomor sepatu {data_nomor_sepatu} Cm")

##string multiline
#judul = "\n"+5*"==" + "MULTI LINE" + 5*"=="
#print(judul.center(23))
#print(f"nama anda: {data_nama} \numur: {data_umur} \ntinggi badan: {data_tinggi} " + 
#      f"\nnomor sepatu: {data_nomor_sepatu} Cm")

##string multiline (triple kutip)
#judul = "\n"+5*"==" + "Triple Kutip" + 5*"=="
#print(judul.center(23))
#data_orang = f""" 
#nama anda   : {data_nama:>5}
#umur        : {data_umur:>10}  
#tinggi badan: {data_tinggi:>10}
#nomor sepatu: {data_nomor_sepatu:>7} Cm
#"""#dia akan print sesuai posisi yang kita tulis
#print(data_orang)


#import datetime as me

#hari_ini = me.date.today()

#tanggal = int(input("Masukan Tanggal : "))
#bulan   = int(input("Masukan Bulan   : "))
#tahun   = int(input("Masukan Tahun   : "))

#lahir = me.date(tahun, bulan, tanggal)

## cari ulang tahun berikutnya
#ultah = me.date(hari_ini.year, bulan, tanggal)
#if ultah < hari_ini:
 #   ultah = me.date(hari_ini.year + 1, bulan, tanggal)

#sisa_hari = (ultah - hari_ini).daysali


#print(f"Kamu sudah hidup { (hari_ini - lahir).days } hari")
#print(f"Sisa {sisa_hari} hari lagi menuju ulang tahunmu ☠️")
#print(f"kamu lahir pada hari {lahir:%A}")

#nama = input("Masukan nama kamu: ")

#if nama == "ali":
#    print("Ali adalah pacar nya dinda!!")
#else:
#    print("Dinda pujaan hati ku")

#print(f"Terimakasih {nama}")

#angka = int(input("masukan nilai kamu: "))
#if angka == 0:
#    angka += 100
#    print(angka)
#elif angka >= 10:
#    angka *= (7+5)
#    print(angka)
#else:
#    angka-= 4
#    print(angka)

#print(5*"=" + " SELAMAT DATANG DI TOKO " + 5*"=")
#
## daftar menu (pakai dictionary biar rapi)
#menus = {
#    "Makanan": {
#        1: ("Nasi bakar", 21000),
#        2: ("Ayam penyet", 23000),
#        3: ("Nasi kebuli", 25000),
#        4: ("Ayam goreng", 20000),
#        5: ("Roti bakar", 5000)
#    },
#    "Minuman": {
#        1: ("Es teh manis", 3000),
#        2: ("Es jeruk", 4000),
#        3: ("Es kelapa", 8000),
#        4: ("Es teh tawar", 2000),
#        5: ("Air putih", 0)
#    },
#    "Dessert": {
#        1: ("Puding coklat", 12000),
#        2: ("Cheesecake", 15000),
#        3: ("Donat", 8000),
#        4: ("Brownies", 10000),
#        5: ("Es krim", 7000)
#    },
#    "Fruit": {
#        1: ("Apel", 5000),
#        2: ("Jeruk", 6000),
#        3: ("Semangka", 8000),
#        4: ("Mangga", 7000),
#        5: ("Pisang", 4000)
#    }
#}
#
#total_harga = 0
#pesanan = []
#
#while True:
#    print("""
#    Pilih Menu di bawah:
#    1. Makanan
#    2. Minuman
#    3. Dessert
#    4. Fruit
#    5. Selesai
#    """)
#
#    kategori = int(input("Pilih kategori (1-5): "))
#
#    if kategori == 5:
#        break  
#
#    kategori_list = list(menus.keys())
#    if 1 <= kategori <= 4:
#        kategori_nama = kategori_list[kategori-1]
#        print(f"\n=== {kategori_nama} ===")
#        for no, (nama, harga) in menus[kategori_nama].items():
#            print(f"{no}. {nama} - {harga} IDR")
#
#        pilihan = int(input("Pilih nomor menu: "))
#        if pilihan in menus[kategori_nama]:
#            nama_item, harga_item = menus[kategori_nama][pilihan]
#            pesanan.append(nama_item)
#            total_harga += harga_item
#            print(f"✔ {nama_item} ditambahkan ke pesanan. (+{harga_item} IDR)")
#        else:
#            print("Pilihan tidak valid!")
#    else:
#        print("Kategori tidak valid!")
#
#print("\n=== PESANAN ANDA ===")
#for item in pesanan:
#    print(f"- {item}")
#print(f"Total harga: {total_harga:,} IDR")
#print("Terimakasih sudah memesan 🙏")

#kumpulan data
#data_pertama = [1,2,4]
#if len(data_pertama) > 1:
#    for ali in [1,2]:
#        ali += 1
#print(ali)

#int
data_elegant = [1,4,5,7]
print(data_elegant)

#string
data_string = ["ali","farhan","daffa","kevin"]
print(data_string[2])

#data boolean
data_boolean = [True,False,True,False]
print(data_boolean)

#data campuran
data_campuran = [1,"ali",2,"dinda"]
print(data_campuran)

#alternatif
membaca = range
data_alternatif = list(membaca(0,10,3))

print(data_alternatif)

#loop dalem membuat list dengan for loop
list_pake_list = [i**2 for i in range(0,100,2)]
print(list_pake_list)

#membuat list pake for  pake if
list_pake_for_if = [i for i in range(0, 20) if i != 5 ]
print(list_pake_for_if)
#genap
list_pake_for_if = [i for i in range(0, 20) if i % 2 == 0 ]
print(list_pake_for_if)

#gajil
list_pake_for_if = [i**2 for i in range(0, 30) if i % 2 != 0 ]
print(list_pake_for_if)