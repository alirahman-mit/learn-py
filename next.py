# operasi yang dapat menggunakan singkatan
# operasi di tambahdengan assigment

#a = 5 #ini adalah assignment
#print('nilai a =', a)
#a += 1
#print('nilai a =', a)
#b=3
#b *= 1
#print('nilai b =', b)
#b /= 10
#print('nilai b =', b)
#b -= 4
#print('nilai b=', b)
#c = 100
#c %= 6
#print ('nilai c % 6 hasil nya: ',c)
###STRING###
#data = 'aku adalah ali'
#print(type(data))
#print('"HALO APAKABAR?"')
#print('Al\'i adalah anak yang rajin dan menjadi anak yang sukses dunia akhirat')
#print('hari jum\'at adalah hari yang mulia dari umat islam')


##backspace
#print('C:\\ALI\\KOST')
#print('ali anak hebat \t | \t terbaik \t | \tJENIUS')
##backspace
#print('ali anak hebat \b | \b terbaik \b | \bJENIUS')


#print(r"""
#Nama : Ali Rahman
#Umur : 18 tahun
#Kelas : Kuliah 2 Artificial intelegent
#Alamat : NewYork City
#""")

#nama1 = 'Ali'
#nama2 = 'Dinda'
#nama3 = 'Rahman'
#
#nama_lengkap = nama1 +" "+ nama2 +" "+ nama3
#print(nama_lengkap)
#panjang = len(nama_lengkap) #menghitung string
#print(panjang)
#
#print('panjang dari ' + nama_lengkap + ' adalah ' + str(panjang))
#d = 'Dinda'
#status = d in nama_lengkap
#print(d + ' ada di ' + nama_lengkap + ' = ' + str(status))
#
#D = 'david'
#status = D not in nama_lengkap
#print(D + ' ada di ' + nama_lengkap + ' = ' + str(status))
#
##index_user = int(input('masukan index ke- '))
##print('index ke ' + str(index_user) + ' adalah ' + nama_lengkap[index_user] )
#print('index ke- [0:3] adalah ' + nama_lengkap[0:3] ) #ini adalah slicing atau bisa kita panggi sampai ke ? gitu
#print('index ke- [0,2,4,6,8,10] adalah ' + nama_lengkap[0:10:2] ) 


#OPREATOR DALAM METHODa
#input_user = input('isi nama lengkap kamu: ')
#input_user = input_user.upper()
#print('hasil upper : ' + input_user)
#print('hasil lower: ' + input_user.lower())


#asep = "pakaian"
#a = asep.isupper()
#print("hasil menunjukan bahwa pakaian anda adalah: "+ str(a))

###isalpha <-- ini untuk mengecek semua huruf
###isalnum <-- ini untuk mengecek huruf dan angka
###isdecimal <-- untuk mengecek angaka
###isspace <-- untuk mengecek spasi
###istitle <-- untuk mengecek setiap awal kata huruf besar

##ngechek pake startswith() dan endswith()
#cek = "aku adalah anak hebat".startswith("adalah")
#print("checkk pertama hasil nya: ", cek) 
#cek2 = "aku tau aku akan sukses makanya aku berusaha".endswith("berusaha")
#print("checkk pertama hasil nya: ", cek2) 

### mengubah komponen join() dan split()
#pisah = ['aku',' sayang',' dinda']
#gabung = ' '.join(pisah)
#print(gabung)

#gabungan = "akuehmsayangehmdinda"
#print(gabungan.split('ehm'))

###alokasi karakter rjust(), ljust(), center()
#kanan = "kanan".rjust(20, "=")
#print("_" + kanan + "_")

#kanan = "kanan".ljust(20, "=")
#print("_" + kanan + "_")

#kanan = "kanan".center(20, "=")
#print("_" + kanan + "_")

#kanan = "kanan".strip(":") #untuk menghilangkan space
#print("_" + kanan + "_")