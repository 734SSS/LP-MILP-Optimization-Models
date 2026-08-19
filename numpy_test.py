import numpy as np


talep = np.array([180, 250, 220, 100])

maliyet = np.array([3, 2, 5, 4])

isimler = np.array(["A", "B", "C", "D"])

baraj = 800


#toplam talep
toplam_talep=talep.sum()

print(toplam_talep)
#toplam maliyet
toplam_maliyet = np.dot(talep, maliyet)

print(toplam_maliyet)

#barajda kalan su
kalan_su=baraj-toplam_talep

print(kalan_su)

#su yeterli mi

if toplam_talep<=baraj:
    print("su yeterli")

else:
    print("su yeterli değil")


#en yüksek talebe sahip şehir
print(isimler[talep.argmax()])

#en yüksek maliyete sahip şehir
tam_maliyet=talep*maliyet

print(isimler[tam_maliyet.argmax()])


#dizi boyutu öğrenme

a = np.array([[10,20,30],[40,50,60],[70,80,90]])
print(a.shape)
print("satır",a.shape[0])
print("sütun",a.shape[1])

print(a.shape)      # Boyut
print(a.ndim)       # Kaç boyutlu?
print(a.size)       # Toplam eleman sayısı



#indexing
a = np.array([
    [5,10,15],
    [20,25,30],
    [35,40,45]
])


print(a[1,1])
print(a[2])
print(a[:,0])
print(a[:,2])
print(a[0,2])


#Slicing

a = np.array([
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
    [13,14,15,16]
])

print(a[:2])
print(a[2:])
print(a[:,0:3])
print(a[:,2:])
print(a[1:3,1:3])

#Broadcasting ⭐⭐⭐⭐⭐

import numpy_test as np

talep = np.array([100,150,200,250])
ek_su = np.array([10,20,30,40])

print(talep + 20)

print(talep * 2)

print(talep / 100)

nwarr = talep + ek_su
print(nwarr)


#Reshape ⭐⭐⭐⭐⭐ burada şeklini değiştirdiklerimizi yeni değişkene
#aktarmadığımızdan a.shape 8 çıktısı verecek

a = np.array([10,20,30,40,50,60,70,80])

print(a.reshape((2,4)))
print(a.shape)
print(a.reshape((4,2)))
print(a.shape)
print(a.reshape(2,-1))
print(a.shape)
print(a.reshape(-1,4))
print(a.shape)


#Transpose
a = np.array([
    [5,10,15],
    [20,25,30]
])

print(a)
print(a.shape)
print(a.T)
print(a.T.shape)


#bazı methodlar

a = np.array([10, 50, 20, 40])

print(a.max)
print(a.mean)
print(a.min)
print(a.argmax)
print(a.argmin)


#random
a = np.random.random(5) #0 ile 1 arasında rastgele sayı 5 uzunluk
a = np.random.randint(1, 10, size=5) #1 ile 10 arasında 5 boyutlu rastgele sayılı
a = np.random.randint(0, 100, (3,4)) #3 satır 4 sütun 0-100 arası matris rastgele


#matris operation
a = np.random.randint(0, 100, (3,4))
b = np.random.randint(0, 100, (4,2))
c = a @ b  # matris çarpımı (3,4 ve (4,7))


#örnek
capacity = 1000  # m³
cities = np.array(["A", "B", "C", "D"])
demand = np.array([180, 260, 150, 220])
cost = np.array([3, 5, 2, 4])
min_supply = np.array([100, 150, 120, 130])
loss_rate = np.array([0.05, 0.08, 0.03, 0.06])
initial_water = 900
toplam_talep = demand.sum()
kalan_su = initial_water - toplam_talep

if kalan_su>0 :
    print("su yeterli")

else:
    print("kriz")

öncelik=demand/cost
print(öncelik)    

sıralı_idx=np.argsort(-öncelik)
verilen_su = np.zeros(len(cities))
water = initial_water

for i in sıralı_idx:
    if water>demand[i]:
        verilen_su[i]=demand[i]
        water-=demand[i]

    else:
        verilen_su[i]=water
        water=0
        break

for i in sıralı_idx:
    print(cities[i], "->", verilen_su[i], "m³")