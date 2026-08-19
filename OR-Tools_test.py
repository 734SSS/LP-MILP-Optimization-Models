from ortools.linear_solver import pywraplp

#linear programming
solver = pywraplp.Solver.CreateSolver("GLOP")
x_A = solver.NumVar(0, solver.infinity(), "x_A")
x_B = solver.NumVar(0, solver.infinity(),"x_B")
x_C = solver.NumVar(0, solver.infinity(),"x_C")

solver.Minimize(3*x_A+5*x_B+2*x_C)
solver.Add(x_A + x_B + x_C <= 1000)
solver.Add(x_A >= 200)
solver.Add(x_B >= 100)
solver.Add(x_C >= 150)
status = solver.Solve()
print(x_A.solution_value())
print(x_B.solution_value())
print(x_C.solution_value())
print(solver.Objective().Value())
if status == pywraplp.Solver.OPTIMAL:
    print("Optimal çözüm bulundu.")
else:
    print("Çözüm bulunamadı.")


#mixed integer linear programming
solver = pywraplp.Solver.CreateSolver("SCIP")

x_A = solver.IntVar(0, solver.infinity(), "x_A")
x_B = solver.IntVar(0, solver.infinity(), "x_B")

solver.Maximize(40*x_A + 30*x_B)

solver.Add(4*x_A + 2*x_B <= 40)

status = solver.Solve()

print(x_A.solution_value())
print(x_B.solution_value())
print(solver.Objective().Value())
if status == pywraplp.Solver.OPTIMAL:
    print("Optimal çözüm bulundu.")
else:
    print("Çözüm bulunamadı.")




#CP-SAT
from ortools.sat.python import cp_model

model= cp_model.CpModel()

x = model.NewIntVar(0,10,"x")
y= model.NewIntVar(0,10,"y")
model.add(x+y<=10)
model.Maximize(3*x+2*y)
solver=cp_model.CpSolver()
status = solver.Solve(model)
print(solver.value(model))


model= cp_model.CpModel()

start_A = model.NewIntVar(0, 20, "start_A")
start_B = model.NewIntVar(0, 20, "start_B")
start_C = model.NewIntVar(0, 20, "start_C")
end_A = model.NewIntVar(0, 20, "end_A")
end_B = model.NewIntVar(0, 20, "end_B")
end_C = model.NewIntVar(0, 20, "end_C")


model.Add(end_A == start_A + 3)

model.Add(end_B == start_B + 2)

model.Add(end_C == start_C + 4)

job_A = model.NewIntervalVar(start_A,3,end_A,"job_A")
job_B = model.NewIntervalVar(start_B,2,end_B,"job_B")
job_C = model.NewIntervalVar(start_C,4,end_C,"job_C")

model.AddNoOverlap([job_A,job_B,job_C])

makespan = model.NewIntVar(0, 20, "makespan")

model.AddMaxEquality(
    makespan,
    [end_A, end_B, end_C]
)

model.Minimize(makespan)

solver=cp_model.CpSolver()
status = solver.Solve(model)
print(solver.value(makespan))