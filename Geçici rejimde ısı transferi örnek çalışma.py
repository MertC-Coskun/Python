# -*- coding: utf-8 -*-
"""
Created on Tue Mar 25 20:30:15 2025

@author: Mert Can
"""

from itertools import count
import matplotlib.pyplot as plt

Toda_ilk = int(input("Oda sıcaklıgını celcius cinsinden girin: "))
Tçevre = int(input("Çevre sıcaklıgını celcius cinsinden girin: "))
V = int(input("Oda hacmini m^3 cinsinden girin: "))
Toda = Toda_ilk

U = 0.58
A = 20
ro = 1.225
cp = 1005
t = 1

zaman = []
sicaklik = []

for i in count(start=0, step=1):
    j = ro * V * cp * Toda
    Q = U * A * (Tçevre - Toda) * t
    j = j + Q
    Toda = j / (cp * ro * V)

    treal = t * i
    zaman.append(treal)
    sicaklik.append(Toda)

    if i == 0:
        continue

    if abs(Toda - Tçevre) <= 0.1 * abs(Toda_ilk - Tçevre):
        break

tsaat = treal / 3600



print(f"{treal} saniyede oda sıcaklığı çevre sıcaklığının %90'ına ulaştı.")
print(f"{tsaat:.2f} saatte oda sıcaklığı çevre sıcaklığının %90'ına ulaştı.")

plt.plot(zaman, sicaklik, label='Oda Sıcaklığı', linewidth=2)
plt.axhline(Tçevre, color='r', linestyle='--', label='Çevre Sıcaklığı')
plt.xlabel('Zaman (saniye)')
plt.ylabel('Sıcaklık (°C)')
plt.title('Oda Sıcaklığının Zamanla Değişimi')
plt.legend()
plt.grid(True)
plt.show()
