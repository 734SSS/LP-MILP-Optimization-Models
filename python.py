#değişkenler konusu
baraj = 1200
yagmur = 150
sehir = 400
print(baraj + yagmur - sehir,"M^3 su kaldı")

baraj = 900
sehir = 750

#koşullu ifadeler konusu
if baraj >= sehir:
    print("Barajda yeterli su var")

    kalan_su = baraj - sehir

    if kalan_su < 200:
        print("Uyarı: Kritik su seviyesi!")

else:
    print("Barajda yeterli su yok")



#for döngüsü konusu
baraj = 1000

for i in range(5):
    baraj -= 120
    print("Barajda kalan su miktarı:", baraj, "M^3")

    if baraj < 500:
        print("Kritik seviye!")


#while döngüsü konusu
baraj = 800
 
while baraj > 300:
    baraj-=90
    print(baraj, "M^3")



#liste konusu
sayilar = [10, 20, 30]

sayilar[0] = 99

sayilar.append(40)

sayilar.remove(20)



baraj = 1000
talepler = [120, 150, 200, 180]

for i in talepler:
    baraj -= i
    print(baraj)

    if baraj < 400:
        print("kritik seviye")



#sözlük konusu
sehir = {
    "Malatya": 120,
    "Ankara": 300,
    "İzmir": 250
}

sehir["Malatya"]=150
print(sehir["Malatya"])
del sehir["Malatya"]
sehir["Adana"] = 300


for i in sehirler:
    print(i)

for i in sehirler:
    print(sehirler[i])

for i,j in sehirler.items():
    print(i,j)




#fonksiyon konusu
tuketim=[100,200,150]
def fonk(tuketim,baraj=1000):
    for i in tuketim:
        baraj-=i

    return baraj

print(fonk(tuketim))




#tuple konusu
t=(800,120,150)
print(t[0])

a,b,c=t

baraj= a-b-c

print(baraj)


#küme konusu 
sehirler = [
    "Malatya",
    "Ankara",
    "Malatya",
    "İzmir",
    "Ankara"
]

sehirler1 = set(sehirler)
sehirler1.add("Bursa")
print(sehirler)


#input alma 
baraj = int(input("baraj miktarını girin:"))


#lambda fonksiyonları tek satırlık küçük fonksiyon yazmamızı sağlar
topla = lambda a, b: a + b

print(topla(10, 20))

hesapla = lambda a,b,c: a+b-c
print(hesapla(1000, 150, 300))


#list comprehension
kareler = [i * i for i in range(5)]

print(kareler)

talepler = [80, 120, 160, 200, 240]

talep1=[t for t in talepler if t>150]

talep2=[i*2 for i in talep1]

print(talep2)



#dosya işlemleri r read w write a append
#dosyayı açar okur kapatır
with open("veri.txt", "r") as f:
    icerik = f.read()
    print(icerik)

#satır satır okur
with open("veri.txt", "r") as f:
    for satir in f:
        print(satir)

#dosyaya yazma 
with open("veri.txt", "w") as f:
    f.write("Merhaba Python")

#csv yazma 
with open("veri.csv", "w") as f:
    f.write("sehir,talep\n")
    f.write("A,100\n")
    f.write("B,200\n")

#csv okuma 
with open("veri.csv", "r") as f:
    for line in f:
        print(line)

talepler = [100, 200, 300]
with open("dosya.txt","w") as f:
    for i in talepler:
        f.write(f"{i}\n")

with open("dosya.txt","r") as f:
    for i in f:
        print(i)



#try except
try:
    x = int(input("Sayı: "))
except ValueError:
    print("Sayı girmelisin!")

try:
    with open("veri.txt", "r") as f:
        print(f.read())

except FileNotFoundError:
    print("Dosya bulunamadı!")

    


try:
    x = int(input("Sayı: "))
    x = x / 1000
except Exception as e:
    print("Hata:", e)


#nesne tabanlı
class Baraj:
    def __init__(self, su):
        self.su = su

    def tuket(self, miktar):
        self.su -= miktar


b = Baraj(1000)

b.tuket(200)

print(b.su)




#miras alma
class Sistem:
    def __init__(self, su):
        self.su = su
    
    def talep(self):
        return 0

    def bilgi(self):
        print(self.su)



class AkilliSistem(Sistem):
    def tuket(self, miktar):
        self.su -= miktar



class SehirA(Sistem):
    def talep(self):
        return 100
    

class SehirB(Sistem):
    def talep(self):
        return 200   
    


#abstract class
from abc import ABC, abstractmethod

class Sehir(ABC):

    def __init__(self, isim):
        self.isim = isim

    @abstractmethod
    def talep(self):
        pass


class NormalSehir(Sehir):

    def talep(self):
        return 100    
    


class AkilliSehir(Sehir):

    def talep(self):
        return 100 + 50



