import random
import numpy as np
import matplotlib.pyplot as plt
random.seed(42)

x_RANGE = (0.005, 0.20)          # 5 mm – 20 cm
POP = 60
MUT = 0.2
STEP = 0.002                     # küçük mutasyon adımı
GEN = 300

Tinf = float(input("Region avg T [°C]: "))
Troom = float(input("Room setpoint [°C]: "))
Fprice = float(input("Electricity price [TL/kWh]: "))
Fy = float(input("Insulation annual cost per m thickness [TL/(m²·year·m)]: "))
n = int(input("Amortization period [year]: "))
f = float(input("Short-term industrial loan interest [%/year]: ")) / 100
h1 = float(input("h1: "))
h2 = float(input("h2: "))
h3 = float(input("h3 (=h4): "))

Ey = 100/n + f/2*(1+1/n)
STK = (h1 - h3) / (h2 - h1)      # kontrol: sıfıra yakınsa uyarı verilebilir
print("STK:", STK)

def cost(x):
    K = 1.0 / ((1.0/8.141) + (x/0.04) + (1.0/23.26))
    Q_kWh = K*(Tinf - Troom)*24*365/1000.0
    F1 = (Q_kWh/STK) * Fprice
    F2 = Ey * Fy * x
    return F1 + F2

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

pop = [create() for _ in range(POP)]
best_curve = []

for g in range(GEN):
    pop.sort(key=cost)
    elite = pop[:5]
    best_curve.append(cost(elite[0]))
    nxt = elite[:]
    while len(nxt) < POP:
        p1, p2 = pick(pop), pick(pop)
        nxt.extend(crossover(p1, p2))
    pop = nxt[:POP]

best = min(pop, key=cost)
print(f"En iyi x = {best:.6f} m, Toplam maliyet = {cost(best):.2f} TL/m²·yıl")
plt.plot(best_curve); plt.xlabel("Nesil"); plt.ylabel("En düşük maliyet"); plt.title("Yakınsama"); plt.show()
