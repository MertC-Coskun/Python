# -*- coding: utf-8 -*-
"""
Economical Insulation Thickness Calculation for Cold Storage
"""

import random
import numpy as np
import matplotlib.pyplot as plt
random.seed(42)

# ==== Kullanıcı Girdileri ====
x_RANGE = (0.005, 0.20)          # m (5 mm – 20 cm)
POP = 60                         # popülasyon büyüklüğü
MUT = 0.2                        # mutasyon oranı
STEP = 0.002                     # mutasyon adımı (m)
GEN = 300                        # jenerasyon sayısı

Tinf = float(input("Region avg T [°C]: "))
Troom = float(input("Room setpoint [°C]: "))
Fprice = float(input("Electricity price [TL/kWh]: "))
Fy = float(input("Insulation unit price incl. application [TL/m^3]: "))
n = int(input("Amortization period [year]: "))
f = float(input("Short-term industrial loan interest [%/year]: "))
h1 = float(input("h1: "))
h2 = float(input("h2: "))
h3 = float(input("h3 (=h4): "))

# ==== Katsayılar ====
f1 = f / 100.0
Ey = 100/n + f1/2*(1 + 1/n)      # % cinsinden
Ey = Ey / 100.0                  # ondalığa çevir (kitapta da böyle yapılmış)
STK = (h1 - h3) / (h2 - h1)

# ==== Maliyet Fonksiyonu ====
def cost(x):
    # Isı geçiş katsayısı
    K = 1.0 / ((1.0/8.141) + (x/0.04) + (1.0/23.26))
    # Yıllık enerji gideri
    Q_kWh = K*(Tinf - Troom)*24*365/1000.0
    F1 = (Q_kWh / STK) * Fprice
    # Yıllıklaştırılmış yatırım gideri
    F2 = Ey * Fy * x   # A=1 m² kabulü
    return F1 + F2

# ==== GA Fonksiyonları ====
def create():
    return random.uniform(*x_RANGE)

def mutate(x):
    if random.random() < MUT:
        x += random.uniform(-STEP, STEP)
    return max(x_RANGE[0], min(x_RANGE[1], x))

def crossover(p1, p2):
    if random.random() < 0.9:
        a = random.uniform(0.3, 0.7)
        c1 = a*p1 + (1-a)*p2
        c2 = (1-a)*p1 + a*p2
        return [mutate(c1), mutate(c2)]
    return [mutate(p1), mutate(p2)]

def pick(pop):
    t = random.sample(pop, 3)
    return min(t, key=cost)

# ==== GA Döngüsü ====
pop = [create() for _ in range(POP)]
best_curve = []

for g in range(GEN):
    pop.sort(key=cost)
    elite = pop[:5]  # elitizm
    best_curve.append(cost(elite[0]))
    nxt = elite[:]
    while len(nxt) < POP:
        p1, p2 = pick(pop), pick(pop)
        nxt.extend(crossover(p1, p2))
    pop = nxt[:POP]

best = min(pop, key=cost)
print(f"Best Thickness x = {best:.6f} m, Total cost = {cost(best):.2f} TL/m²·year")

# ==== Yakınsama Grafiği ====
plt.plot(best_curve)
plt.xlabel("Generation")
plt.ylabel("Lowest Price (TL/m²·year)")
plt.title("Convergence Process of Genetic Algorithm")
plt.show()
