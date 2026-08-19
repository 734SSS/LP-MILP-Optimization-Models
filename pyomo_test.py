from pyomo.environ import *

model = ConcreteModel()

#model.x = Var(domain=Reals)
#model.x = Var(domain=NonNegativeReals)
#model.x = Var(domain=Integers)
#model.x = Var(domain=Binary)


model.x_A = Var(domain=NonNegativeReals)
model.x_B = Var(domain=NonNegativeReals)
model.x_C = Var(domain=NonNegativeReals)

model.objective = Objective(expr=40*model.x_A+30*model.x_B,sense=maximize)
model.constraint1= Constraint(expr=4*model.x_A+2*model.x_B<=40)
model.constraint2= Constraint(expr=3*model.x_A+5*model.x_B<=40)
solver = SolverFactory("glpk")
solver.solve(model)
print(model.x_A.value)
print(model.x_B.value)
print(model.x_C.value)

model.CITIES = Set(initialize=["A", "B", "C"])

model.x = Var(model.CITIES, domain=NonNegativeReals)

model.profit = Param(
    model.CITIES,
    initialize={
        "A": 40,
        "B": 30,
        "C": 20
    }
)


model.objective = Objective(expr=sum(
    mdoel.profit[i] * model.c[i]
    for i in model.CITIES),
    sense=maximize)
