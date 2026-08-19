import pulp as pl

x_A = pl.LpVariable("x_A", lowBound=0)
x_B = pl.LpVariable("x_B", lowBound=0)

model = pl.LpProblem("Kar", pl.LpMaximize)

model += 10*x_A + 7*x_B

model += x_A + x_B <= 80

model += x_A >= 20

model += x_B >= 15

model.solve()

print(x_A.varValue)

print(pl.value(model.objective)) #model en yüksek kaç verdi

print(pl.LpStatus[model.status]) #model başarılı mı


baraj=1000
x_A = pl.LpVariable("x_A", lowBound=0)
x_B = pl.LpVariable("x_B", lowBound=0)
x_C = pl.LpVariable("x_C", lowBound=0)


model = pl.LpProblem("Kar", pl.LpMaximize)

model +=x_A*3+x_B*5+x_C*2
model += x_A>=200
model += x_B>=100
model += x_C>=150
model += x_A+x_B+x_C<=baraj

model.solve()
print(x_A.varValue)
print(x_B.varValue)
print(x_C.varValue)

print(pl.value(model.objective)) #model en yüksek kaç verdi

print(pl.LpStatus[model.status]) #model başarılı mı


x_A = pl.LpVariable("x_A", lowBound=0)
x_B = pl.LpVariable("x_B", lowBound=0)

model = pl.LpProblem("Uretim_Planlama", pl.LpMaximize)
model +=40*x_A+30*x_B
model +=4*x_A+2*x_B<=40

model.solve()
print(x_A.varValue)
print(x_B.varValue)

print(pl.value(model.objective)) #model en yüksek kaç verdi

print(pl.LpStatus[model.status]) #model başarılı mı



x_A = pl.LpVariable("x_A", lowBound=0)
x_B = pl.LpVariable("x_B", lowBound=0)

model = pl.LpProblem("Uretim_Planlama", pl.LpMaximize)
model += 50*x_A+40*x_B
model += 4*x_A+2*x_B<=40
model += 3*x_A+5*x_B<=60

model.solve()

print(x_A.varValue)
print(x_B.varValue)

print(pl.value(model.objective))

print(pl.LpStatus[model.status])