import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# 1. Değişkenleri Tanımlayalım
N = 64  # Veri tabanındaki toplam eleman sayısı
target_index = 42  # Aradığımız hedefin indeksi
optimal_iterations = int(np.pi / 4 * np.sqrt(N))  # Grover için optimum tekrar sayısı

# Başlangıç durumu: Süperpozisyon (Her elemanın bulunma olasılığı eşit)
initial_amplitude = 1.0 / np.sqrt(N)
amplitudes = np.full(N, initial_amplitude)

# Animasyon karelerini ve başlıklarını tutacağımız listeler
frames = []
titles = []

# Başlangıç durumunu kaydet
frames.append(amplitudes.copy())
titles.append("Başlangıç: Süperpozisyon (Tüm olasılıklar eşit)")

# 2. Grover İterasyonları
for i in range(optimal_iterations):
    # --- Adım 1: Oracle (Kâhin) ---
    # Aranan elemanın işaretini tersine çevirir (Faz dönüşümü)
    amplitudes[target_index] = -amplitudes[target_index]
    frames.append(amplitudes.copy())
    titles.append(f"İterasyon {i+1}: Oracle (Hedefin işaretini eksiye çevirdi)")
    
    # --- Adım 2: Difüzyon (Ortalamaya Göre Tersyüz Etme) ---
    mean_amplitude = np.mean(amplitudes)
    # Yeni genlik = Ortalamadan uzaklığın simetriği
    amplitudes = 2 * mean_amplitude - amplitudes
    frames.append(amplitudes.copy())
    titles.append(f"İterasyon {i+1}: Difüzyon (Hedefin genliği büyüdü, diğerleri küçüldü)")

# 3. Animasyonun Çizdirilmesi
fig, ax = plt.subplots(figsize=(10, 6))

def update(num):
    ax.clear()
    current_amplitudes = frames[num]
    
    # Çubuk grafiğini çiz
    bars = ax.bar(range(N), current_amplitudes, color='skyblue')
    
    # Aradığımız hedefi kırmızı renkle vurgula
    bars[target_index].set_color('red')
    
    # 0 çizgisini (X ekseni) belirginleştir ki eksiye düşme net görülsün
    ax.axhline(0, color='black', linewidth=1)
    
    # Eksen ayarları
    ax.set_ylim(-1.0, 1.2)
    ax.set_xlabel("Veri Tabanı İndeksleri", fontsize=12)
    ax.set_ylabel("Olasılık Genliği (Amplitude)", fontsize=12)
    ax.set_title(titles[num], fontsize=14, fontweight='bold')

# Animasyonu oluştur (Her adım 1.5 saniye ekranda kalır)
ani = animation.FuncAnimation(fig, update, frames=len(frames), 
                              interval=1500, repeat=False)

plt.show()