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
        "Vectors",
        "neb_vectors",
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
    "https://www.youtube.com/watch?v=J3mS_f6UvV8",
    "https://www.youtube.com/watch?v=ml4NSzCQrqk",
    "https://www.youtube.com/watch?v=6m6Wz8pL29o"
]

# 40 EASY (Difficulty 1-3)
scalars = ["Mass", "Length", "Time", "Temperature", "Distance", "Speed", "Work", "Money", "Electric Current", "Energy", "Power", "Volume", "Density", "Pressure", "Frequency", "Potential", "Flux", "Resistance", "Entropy", "Heat"]
vectors = ["Velocity", "Force", "Displacement", "Acceleration", "Momentum", "Torque", "Weight", "Electric Field", "Magnetic Field", "Impulse", "Angular Velocity", "Angular Acceleration", "Electric Dipole Moment", "Magnetic Moment", "Force Gradient", "Stress", "Poynting Vector", "Current Density", "Angular Momentum", "Linear Momentum"]

for i in range(20):
    s = scalars[i]
    v = vectors[i]
    add_q(f"Which of the following is a scalar quantity?", s, v, vectors[(i+1)%20], vectors[(i+2)%20], s, "Scalars have no direction", f"Step 1: Identify magnitude and direction requirements. Step 2: {s} only has magnitude. Step 3: Conclusion {s} is scalar.", random.randint(1,3), random.choice(res_list))

for i in range(20):
    v = vectors[i]
    s = scalars[i]
    add_q(f"Which of the following is a vector quantity?", s, v, scalars[(i+1)%20], scalars[(i+2)%20], v, "Vectors have direction", f"Step 1: Analyze if direction is essential. Step 2: {v} requires both magnitude and direction. Step 3: It follows vector algebra.", random.randint(1,3), random.choice(res_list))

# 40 MEDIUM (Difficulty 4-7)
for i in range(10):
    p = random.randint(3, 10)
    q = random.randint(3, 10)
    res = round(math.sqrt(p*p + q*q), 2)
    add_q(f"Find the magnitude of the resultant of two perpendicular vectors {p} N and {q} N.", f"{p+q} N", f"{abs(p-q)} N", f"{res} N", f"{p*q} N", f"{res} N", "Use Pythagoras theorem", f"Step 1: Formula R = sqrt(P^2 + Q^2). Step 2: Square both: {p*p} and {q*q}. Step 3: Sum them: {p*p + q*q}. Step 4: Take root: {res}.", random.randint(4,7), random.choice(res_list))

for i in range(10):
    p = random.randint(5, 12)
    angle = 60
    res = round(math.sqrt(p*p + p*p + 2*p*p*0.5), 2)
    add_q(f"Two equal vectors of magnitude {p} units act at an angle of 60 degrees. Find their resultant.", f"{p} units", f"{res} units", f"{p*2} units", f"{p*1.5} units", f"{res} units", "R = 2P cos(theta/2)", f"Step 1: Use R = 2P cos(theta/2). Step 2: theta/2 = 30. Step 3: cos(30) = 0.866. Step 4: R = 2 * {p} * 0.866 = {res}.", random.randint(4,7), random.choice(res_list))

for i in range(10):
    ax, ay = random.randint(1, 6), random.randint(1, 6)
    bx, by = random.randint(1, 6), random.randint(1, 6)
    dot = ax*bx + ay*by
    add_q(f"Calculate the dot product of Vector A = {ax}i + {ay}j and Vector B = {bx}i + {by}j.", f"{dot}", f"{ax*bx}", f"{ay*by}", f"{dot+1}", f"{dot}", "Multiply corresponding components", f"Step 1: Multiply i-components: {ax}*{bx}={ax*bx}. Step 2: Multiply j-components: {ay}*{by}={ay*by}. Step 3: Add results: {ax*bx}+{ay*by}={dot}.", random.randint(4,7), random.choice(res_list))

for i in range(10):
    ax, ay = random.randint(1, 4), random.randint(1, 4)
    bx, by = random.randint(1, 4), random.randint(1, 4)
    area = abs(ax*by - ay*bx)
    add_q(f"Find the area of a parallelogram defined by vectors A = {ax}i + {ay}j and B = {bx}i + {by}j.", f"{area} sq units", f"{area+5} sq units", f"{area*2} sq units", f"{area/2} sq units", f"{area} sq units", "Magnitude of cross product gives area", f"Step 1: Area = |AxBy - AyBx|. Step 2: Calculate products: {ax}*{by}={ax*by} and {ay}*{bx}={ay*bx}. Step 3: Find absolute difference: {area}.", random.randint(4,7), random.choice(res_list))

# 20 HARD (Difficulty 8-10)
add_q("If |A + B| = |A| + |B| then the angle between vectors A and B is?", "0 degrees", "90 degrees", "180 degrees", "120 degrees", "0 degrees", "Resultant is max", "Step 1: R = sqrt(A^2+B^2+2ABcos theta). Step 2: Set R = A+B. Step 3: (A+B)^2 = A^2+B^2+2AB. Step 4: Comparison shows cos theta = 1 so theta = 0.", random.randint(8,10), random.choice(res_list))
add_q("If |A + B| = |A - B| then the angle between vectors A and B is?", "0 degrees", "90 degrees", "180 degrees", "45 degrees", "90 degrees", "Squaring both sides", "Step 1: Square both sides: (A+B)^2 = (A-B)^2. Step 2: A^2+B^2+2ABcos theta = A^2+B^2-2ABcos theta. Step 3: 4ABcos theta = 0. Step 4: cos theta = 0 so theta = 90.", random.randint(8,10), random.choice(res_list))
add_q("Resultant of two equal vectors P is also P. What is the angle between them?", "60 degrees", "90 degrees", "120 degrees", "180 degrees", "120 degrees", "Use R = 2P cos(theta/2)", "Step 1: P = 2P cos(theta/2). Step 2: 0.5 = cos(theta/2). Step 3: theta/2 = 60 degrees. Step 4: theta = 120 degrees.", random.randint(8,10), random.choice(res_list))
add_q("Direction of A x B where A points Up and B points North is?", "South", "East", "West", "Down", "West", "Use Right Hand Screw Rule", "Step 1: Point fingers along Up. Step 2: Curl towards North. Step 3: Thumb points West.", random.randint(8,10), random.choice(res_list))
add_q("If the scalar and vector products of two vectors are zero then what is the conclusion?", "They are parallel", "They are perpendicular", "One of them is a null vector", "They are unit vectors", "One of them is a null vector", "Consider properties of sin and cos", "Step 1: A.B=0 implies cos theta=0. Step 2: AxB=0 implies sin theta=0. Step 3: Both cannot be zero simultaneously for nonzero vectors. Step 4: Thus A or B is null.", random.randint(8,10), random.choice(res_list))

for i in range(15):
    ax, ay, az = random.randint(2, 6), random.randint(2, 6), random.randint(2, 6)
    mag = round(math.sqrt(ax*ax + ay*ay + az*az), 2)
    add_q(f"What is the magnitude of vector A = {ax}i + {ay}j + {az}k?", f"{mag}", f"{ax+ay+az}", f"{ax*ay}", f"{mag*1.1}", f"{mag}", "3D Pythagoras formula", f"Step 1: Use |A| = sqrt(Ax^2 + Ay^2 + Az^2). Step 2: Square components: {ax*ax} {ay*ay} {az*az}. Step 3: Sum them: {ax*ax+ay*ay+az*az}. Step 4: Root: {mag}.", random.randint(8,10), random.choice(res_list))

# Header
print("id,topic,topic_unique,question,answer1,answer2,answer3,answer4,correct_answer,hint,explaination,difficulty_level,resources,rating")
for row in questions:
    print(",".join(map(str, row)))
