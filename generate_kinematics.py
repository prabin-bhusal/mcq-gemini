import math
import random

id_counter = 1
questions = []

def add_q(q, a1, a2, a3, a4, ca, hint, exp, diff, res):
    global id_counter
    def clean(text):
        return str(text).replace(",", " and ")
    
    questions.append([
        id_counter,
        "Kinematics",
        "neb_kinematics",
        clean(q),
        clean(a1),
        clean(a2),
        clean(a3),
        clean(a4),
        clean(ca),
        clean(hint),
        clean(exp),
        clean(diff),
        clean(res),
        3
    ])
    id_counter += 1

res_list = [
    "https://www.youtube.com/watch?v=R_fPjH83A4A", # Kinematics playlist or similar
    "https://www.youtube.com/watch?v=ml4NSzCQrqk",
    "https://www.youtube.com/watch?v=J3mS_f6UvV8"
]

# 40 EASY (Difficulty 1-3)
# 5: Definitions
add_q("The branch of mechanics that deals with motion without considering its causes is?", "Statics", "Kinematics", "Dynamics", "Thermodynamics", "Kinematics", "No causes means Kinematics", "Step 1: Define Statics (rest). Step 2: Define Dynamics (causes). Step 3: Define Kinematics (motion only). Step 4: Correct answer is Kinematics.", 2, res_list[0])
add_q("Motion and rest are which of the following?", "Absolute terms", "Relative terms", "Scalar terms", "Vector terms", "Relative terms", "Everything depends on observer", "Step 1: Consider an observer in a train. Step 2: To him the train is at rest. Step 3: To someone outside the train is moving. Step 4: Thus they are relative.", 1, res_list[0])
add_q("A body is said to be at rest if it does not change its position with respect to?", "Time", "Surroundings", "Itself", "Its mass", "Surroundings", "Reference frame is key", "Step 1: Motion is change of position with time relative to surroundings. Step 2: If no change occurs it is rest. Step 3: Reference is surroundings.", 1, res_list[0])
add_q("Kinematics is based on which of the following variables?", "Mass and Force", "Position and Time", "Temperature and Pressure", "Energy and Momentum", "Position and Time", "Focus on motion description", "Step 1: Kinematics describes where and when. Step 2: Force is for dynamics. Step 3: Position and time are core variables.", 2, res_list[0])
add_q("Can an object be at rest and in motion at the same time?", "No never", "Yes relative to different observers", "Only in vacuum", "Only at light speed", "Yes relative to different observers", "Relative nature of motion", "Step 1: Passenger in a bus is at rest relative to driver. Step 2: Same passenger is in motion relative to ground. Step 3: Conclusion is Yes.", 2, res_list[0])

# 10: Distance vs Displacement
for i in range(5):
    r = random.randint(5, 20)
    dist = round(math.pi * r, 2)
    disp = 2 * r
    add_q(f"An object moves along a semi-circular path of radius {r} m. Find its distance and displacement.", f"{dist} m and {disp} m", f"{disp} m and {dist} m", f"{2*dist} m and 0 m", f"{dist} m and {r} m", f"{dist} m and {disp} m", "Distance is path length and displacement is shortest path", f"Step 1: Distance = half circumference = pi * r = {dist}. Step 2: Displacement = diameter = 2 * r = {disp}.", 3, res_list[0])

for i in range(5):
    l = random.randint(3, 10)
    w = random.randint(3, 10)
    dist = l + w
    disp = round(math.sqrt(l*l + w*w), 2)
    add_q(f"A person walks {l} m East and then {w} m North. Find the magnitude of displacement.", f"{dist} m", f"{disp} m", f"{l} m", f"{w} m", f"{disp} m", "Use Pythagoras theorem", f"Step 1: Draw right triangle. Step 2: Disp = sqrt({l}^2 + {w}^2). Step 3: Calculate sqrt({l*l} + {w*w}) = {disp}.", 3, res_list[1])

# 10: Speed vs Velocity (basic)
add_q("The ratio of total distance to total time is called?", "Average Velocity", "Average Speed", "Instantaneous Speed", "Uniform Velocity", "Average Speed", "Total distance/Total time", "Step 1: Recall definition of speed. Step 2: Total path over total time is the average speed.", 1, res_list[1])
add_q("Which of the following is a vector quantity?", "Speed", "Distance", "Velocity", "Time", "Velocity", "Velocity has direction", "Step 1: Speed and distance are scalars. Step 2: Time is scalar. Step 3: Velocity is displacement per time which is vector.", 1, res_list[1])
add_q("Uniform velocity means the body covers?", "Equal distance in equal time", "Equal displacement in equal time", "Variable displacement in equal time", "Equal distance in variable time", "Equal displacement in equal time", "Velocity is vector", "Step 1: Velocity includes direction. Step 2: Uniform means constant magnitude and direction. Step 3: Equal displacement in equal time.", 2, res_list[1])
for i in range(7):
    d = random.randint(100, 500)
    t = random.randint(10, 50)
    v = round(d/t, 2)
    add_q(f"A car travels {d} m in {t} s. What is its average speed?", f"{v} m/s", f"{v*2} m/s", f"{v/2} m/s", f"{v+10} m/s", f"{v} m/s", "Speed = distance / time", f"Step 1: Total distance = {d}. Step 2: Total time = {t}. Step 3: Speed = {d}/{t} = {v}.", 2, res_list[1])

# 10: Acceleration (basic)
add_q("The rate of change of velocity is known as?", "Speed", "Displacement", "Acceleration", "Momentum", "Acceleration", "a = dv/dt", "Step 1: Definition of acceleration. Step 2: Change in velocity over time. Step 3: Result is acceleration.", 1, res_list[1])
add_q("What is the SI unit of acceleration?", "m/s", "m*s", "m/s^2", "m^2/s", "m/s^2", "Velocity/Time unit", "Step 1: Velocity is m/s. Step 2: Time is s. Step 3: Unit is (m/s)/s = m/s^2.", 1, res_list[1])
add_q("If the velocity of a body is constant its acceleration is?", "Positive", "Negative", "Zero", "Infinite", "Zero", "dv = 0", "Step 1: Acceleration is dv/dt. Step 2: If v is constant then dv = 0. Step 3: Acceleration = 0/dt = 0.", 2, res_list[1])
for i in range(7):
    u = random.randint(0, 10)
    v = random.randint(20, 40)
    t = random.randint(2, 10)
    a = round((v-u)/t, 2)
    add_q(f"A body accelerates from {u} m/s to {v} m/s in {t} s. Find the acceleration.", f"{a} m/s^2", f"{a*2} m/s^2", f"{a/2} m/s^2", f"{v} m/s^2", f"{a} m/s^2", "a = (v-u)/t", f"Step 1: Change in velocity = {v}-{u} = {v-u}. Step 2: Time = {t}. Step 3: a = {v-u}/{t} = {a}.", 3, res_list[1])

# 5: SUVAT (v=u+at)
for i in range(5):
    u = random.randint(5, 15)
    a = random.randint(1, 5)
    t = random.randint(2, 8)
    v = u + a*t
    add_q(f"A particle starts with velocity {u} m/s and moves with acceleration {a} m/s^2. What is its velocity after {t} s?", f"{v} m/s", f"{v+5} m/s", f"{u} m/s", f"{a*t} m/s", f"{v} m/s", "Use v = u + at", f"Step 1: u={u} and a={a} and t={t}. Step 2: v = {u} + {a}*{t}. Step 3: v = {u} + {a*t} = {v}.", 3, res_list[2])

# 40 MEDIUM (Difficulty 4-7)
# 10: Graphs
add_q("The slope of a displacement-time graph gives?", "Distance", "Speed", "Velocity", "Acceleration", "Velocity", "v = ds/dt", "Step 1: Slope is dy/dx. Step 2: Here it is ds/dt. Step 3: ds/dt is velocity.", 4, res_list[2])
add_q("The slope of a velocity-time graph gives?", "Displacement", "Acceleration", "Force", "Momentum", "Acceleration", "a = dv/dt", "Step 1: Slope is dy/dx. Step 2: Here it is dv/dt. Step 3: dv/dt is acceleration.", 4, res_list[2])
add_q("The area under a velocity-time graph represents?", "Acceleration", "Distance", "Displacement", "Speed", "Displacement", "Integral of v dt", "Step 1: Area is integral of y dx. Step 2: Here it is integral of v dt. Step 3: This equals displacement.", 5, res_list[2])
add_q("A horizontal line in a velocity-time graph means?", "Zero velocity", "Constant acceleration", "Zero acceleration", "Uniform motion", "Zero acceleration", "Slope is zero", "Step 1: Slope of v-t is acceleration. Step 2: Horizontal line has zero slope. Step 3: Acceleration = 0.", 5, res_list[2])
add_q("A parabolic curve in a displacement-time graph indicates?", "Uniform velocity", "Uniform acceleration", "Variable acceleration", "Rest", "Uniform acceleration", "s is proportional to t^2", "Step 1: For uniform a and s = ut + 0.5at^2. Step 2: This is a quadratic in t. Step 3: Graph is a parabola.", 6, res_list[2])
for i in range(5):
    v = random.randint(10, 30)
    t = random.randint(5, 15)
    disp = 0.5 * v * t
    add_q(f"In a v-t graph and a triangle is formed with base {t} s and height {v} m/s. What is the displacement?", f"{disp} m", f"{v*t} m", f"{v/t} m", f"{disp/2} m", f"{disp} m", "Area = 0.5 * base * height", f"Step 1: Displacement is area under v-t graph. Step 2: Area = 0.5 * {t} * {v}. Step 3: Area = {disp}.", 6, res_list[2])

# 10: Relative Velocity (linear)
for i in range(5):
    va = random.randint(40, 60)
    vb = random.randint(20, 30)
    vab = va - vb
    add_q(f"Car A moves at {va} m/s and Car B moves at {vb} m/s in the same direction. What is the velocity of A relative to B?", f"{vab} m/s", f"{va+vb} m/s", f"{va} m/s", f"{vb} m/s", f"{vab} m/s", "Vab = Va - Vb", f"Step 1: Same direction means subtract. Step 2: {va} - {vb} = {vab}.", 5, res_list[0])

for i in range(5):
    va = random.randint(10, 20)
    vb = random.randint(10, 20)
    vab = va + vb
    add_q(f"Two trains are moving towards each other with speeds {va} m/s and {vb} m/s. What is their relative speed of approach?", f"{vab} m/s", f"{abs(va-vb)} m/s", f"{va} m/s", f"{vb} m/s", f"{vab} m/s", "Opposite direction means add", f"Step 1: Opposite directions. Step 2: Relative speed = v1 + v2. Step 3: {va} + {vb} = {vab}.", 5, res_list[0])

# 10: SUVAT (s=ut+1/2at^2, v^2=u^2+2as, snth)
for i in range(4):
    u = 0
    a = random.randint(2, 6)
    t = random.randint(3, 8)
    s = 0.5 * a * t * t
    add_q(f"A body starts from rest and moves with acceleration {a} m/s^2. How much distance does it cover in {t} s?", f"{s} m", f"{a*t} m", f"{0.5*a*t} m", f"{s*2} m", f"{s} m", "s = ut + 0.5at^2", f"Step 1: u=0 and a={a} and t={t}. Step 2: s = 0 + 0.5 * {a} * {t}^2. Step 3: s = 0.5 * {a} * {t*t} = {s}.", 5, res_list[2])

for i in range(3):
    u = random.randint(10, 20)
    a = 2
    s = random.randint(50, 100)
    v2 = u*u + 2*a*s
    v = round(math.sqrt(v2), 2)
    add_q(f"A car with initial velocity {u} m/s accelerates at {a} m/s^2 over {s} m. Find final velocity.", f"{v} m/s", f"{u+a*s} m/s", f"{v2} m/s", f"{u} m/s", f"{v} m/s", "v^2 = u^2 + 2as", f"Step 1: v^2 = {u}^2 + 2*{a}*{s}. Step 2: v^2 = {u*u} + {2*a*s} = {v2}. Step 3: v = sqrt({v2}) = {v}.", 6, res_list[2])

for i in range(3):
    u = random.randint(5, 15)
    a = random.randint(2, 4)
    n = random.randint(3, 6)
    sn = u + (a/2)*(2*n - 1)
    add_q(f"A particle starts with {u} m/s and accelerates at {a} m/s^2. Find distance in the {n}th second.", f"{sn} m", f"{u+a*n} m", f"{u+a*(n-1)} m", f"{sn/2} m", f"{sn} m", "snth = u + a/2(2n-1)", f"Step 1: formula snth = u + (a/2)(2n-1). Step 2: u={u} and a={a} and n={n}. Step 3: sn = {u} + ({a}/2)(2*{n}-1) = {u} + {a/2}*{2*n-1} = {sn}.", 7, res_list[2])

# 10: Motion under gravity
for i in range(5):
    h = random.randint(20, 100)
    g = 9.8
    t = round(math.sqrt(2*h/g), 2)
    add_q(f"A stone is dropped from a tower of height {h} m. How long does it take to reach the ground? (g=9.8)", f"{t} s", f"{t*2} s", f"{h/g} s", f"{h*g} s", f"{t} s", "t = sqrt(2h/g)", f"Step 1: u=0 and a=g=9.8. Step 2: h = 0.5 * g * t^2. Step 3: t = sqrt(2*{h}/9.8) = {t}.", 6, res_list[1])

for i in range(5):
    u = random.randint(20, 40)
    g = 9.8
    h = round((u*u)/(2*g), 2)
    add_q(f"A ball is thrown vertically upwards with velocity {u} m/s. What is the maximum height attained? (g=9.8)", f"{h} m", f"{h*2} m", f"{u/g} m", f"{u*g} m", f"{h} m", "H = u^2 / 2g", f"Step 1: At max height and v=0. Step 2: v^2 = u^2 - 2gh. Step 3: h = u^2 / 2g = {u}^2 / (2*9.8) = {h}.", 6, res_list[1])

# 20 HARD (Difficulty 8-10)
# 5: Projectile (Horizontal)
for i in range(5):
    h = random.randint(50, 150)
    u = random.randint(10, 30)
    g = 9.8
    t = math.sqrt(2*h/g)
    r = round(u * t, 2)
    add_q(f"An airplane flying horizontally at {u} m/s at a height of {h} m drops a package. Find the horizontal range.", f"{r} m", f"{u*h} m", f"{r*2} m", f"{h} m", f"{r} m", "R = u * sqrt(2h/g)", f"Step 1: Time to fall t = sqrt(2*{h}/9.8) = {round(t,2)}. Step 2: Range R = u * t = {u} * {round(t,2)} = {r}.", 8, res_list[0])

# 10: Projectile (Oblique)
for i in range(3):
    u = random.randint(20, 50)
    angle = 30
    g = 9.8
    rad = math.radians(angle)
    t = round((2 * u * math.sin(rad)) / g, 2)
    add_q(f"A projectile is fired with velocity {u} m/s at 30 degrees to horizontal. Find Time of Flight.", f"{t} s", f"{t/2} s", f"{t*2} s", f"{u/g} s", f"{t} s", "T = 2u sin theta / g", f"Step 1: sin(30) = 0.5. Step 2: T = 2 * {u} * 0.5 / 9.8. Step 3: T = {u} / 9.8 = {t}.", 8, res_list[0])

for i in range(3):
    u = random.randint(20, 50)
    angle = 45
    g = 9.8
    rad = math.radians(angle)
    r = round((u * u * math.sin(2*rad)) / g, 2)
    add_q(f"Find the maximum horizontal range of a projectile fired at {u} m/s. (g=9.8)", f"{r} m", f"{r/2} m", f"{u*u/g} m", f"{u/g} m", f"{r} m", "R_max = u^2 / g at 45 deg", f"Step 1: Max range at 45 degrees. Step 2: R = u^2 * sin(90) / g. Step 3: R = {u}^2 / 9.8 = {r}.", 9, res_list[0])

for i in range(2):
    u = random.randint(20, 40)
    angle = 60
    g = 9.8
    rad = math.radians(angle)
    h = round((u*u * (math.sin(rad)**2)) / (2*g), 2)
    add_q(f"A projectile is launched at {u} m/s at an angle of 60 degrees. Find its maximum height.", f"{h} m", f"{h*2} m", f"{u*u/g} m", f"{u/g} m", f"{h} m", "H = u^2 sin^2 theta / 2g", f"Step 1: sin(60) = 0.866. Step 2: sin^2(60) = 0.75. Step 3: H = ({u}^2 * 0.75) / (2 * 9.8) = {h}.", 9, res_list[0])

add_q("If two projectiles are fired at angles theta and 90-theta with same velocity then?", "Their range is same", "Their height is same", "Their time of flight is same", "All are same", "Their range is same", "sin(2*theta) = sin(180-2*theta)", "Step 1: Range formula R = u^2 sin(2*theta)/g. Step 2: For 90-theta and R' = u^2 sin(180-2*theta)/g. Step 3: sin(180-x) = sin x. Step 4: So R = R'.", 8, res_list[0])
add_q("What is the angle of projection for which the horizontal range and maximum height are equal?", "45 degrees", "theta = tan^-1(4)", "60 degrees", "30 degrees", "theta = tan^-1(4)", "Set R = H", "Step 1: R = (u^2 sin 2theta)/g and H = (u^2 sin^2 theta)/2g. Step 2: (2 sin theta cos theta)/g = (sin^2 theta)/2g. Step 3: 2 cos theta = (sin theta)/2. Step 4: tan theta = 4.", 10, res_list[0])

# 5: Relative Velocity (at angles)
for i in range(5):
    va = 10
    vb = 10
    angle = 90
    vab = round(math.sqrt(va*va + vb*vb), 2)
    add_q(f"Two bodies A and B move with same speed 10 m/s in perpendicular directions. Find the relative velocity of A with respect to B.", f"{vab} m/s", "20 m/s", "0 m/s", "10 m/s", f"{vab} m/s", "Vab = sqrt(Va^2 + Vb^2)", f"Step 1: Vab = sqrt(Va^2 + Vb^2 - 2VaVb cos 90). Step 2: cos 90 = 0. Step 3: Vab = sqrt(100 + 100) = sqrt(200) = {vab}.", 10, res_list[0])

# Header
print("id,topic,topic_unique,question,answer1,answer2,answer3,answer4,correct_answer,hint,explaination,difficulty_level,resources,rating")
for row in questions:
    print(",".join(map(str, row)))
