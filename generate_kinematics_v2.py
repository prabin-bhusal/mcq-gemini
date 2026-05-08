import math

def replace_symbols(text):
    if not isinstance(text, str):
        return text
    # Order matters for replacements (e.g., m/s^2 before m/s)
    text = text.replace("m/s^2", "ms⁻²")
    text = text.replace("m/s", "ms⁻¹")
    text = text.replace("sqrt", "√")
    text = text.replace("^2", "²")
    text = text.replace("^3", "³")
    text = text.replace("pi", "π")
    text = text.replace("theta", "θ")
    text = text.replace("degrees", "°")
    text = text.replace("delta", "Δ")
    text = text.replace("*", "×")
    # Remove commas
    text = text.replace(",", " ")
    return text

def get_difficulty(id):
    if id <= 40:
        return (id % 3) + 1  # 1, 2, 3
    elif id <= 80:
        return (id % 4) + 4  # 4, 5, 6, 7
    else:
        return (id % 3) + 8  # 8, 9, 10

questions = []

# 1-10: Definitions and Concepts (Easy)
base_questions = [
    ("The branch of mechanics that deals with motion without considering its causes is?", "Statics", "Kinematics", "Dynamics", "Thermodynamics", "Kinematics", "No causes means Kinematics", "Step 1: Define Statics (rest). Step 2: Define Dynamics (causes). Step 3: Define Kinematics (motion only). Step 4: Correct answer is Kinematics."),
    ("Motion and rest are which of the following?", "Absolute terms", "Relative terms", "Scalar terms", "Vector terms", "Relative terms", "Everything depends on observer", "Step 1: Consider an observer in a train. Step 2: To him the train is at rest. Step 3: To someone outside the train is moving. Step 4: Thus they are relative."),
    ("A body is said to be at rest if it does not change its position with respect to?", "Time", "Surroundings", "Itself", "Its mass", "Surroundings", "Reference frame is key", "Step 1: Motion is change of position with time relative to surroundings. Step 2: If no change occurs it is rest. Step 3: Reference is surroundings."),
    ("Kinematics is based on which of the following variables?", "Mass and Force", "Position and Time", "Temperature and Pressure", "Energy and Momentum", "Position and Time", "Focus on motion description", "Step 1: Kinematics describes where and when. Step 2: Force is for dynamics. Step 3: Position and time are core variables."),
    ("Can an object be at rest and in motion at the same time?", "No never", "Yes relative to different observers", "Only in vacuum", "Only at light speed", "Yes relative to different observers", "Relative nature of motion", "Step 1: Passenger in a bus is at rest relative to driver. Step 2: Same passenger is in motion relative to ground. Step 3: Conclusion is Yes."),
    ("Which of the following is a dimensionless quantity in kinematics?", "Velocity", "Acceleration", "Relative density", "Speed", "Relative density", "Dimensionless means no units", "Step 1: Velocity is L/T. Step 2: Acceleration is L/T². Step 3: Relative density is ratio of same units. Step 4: It is dimensionless."),
    ("A point object is one whose size is?", "Infinite", "Very small compared to distance moved", "Equal to its mass", "Zero always", "Very small compared to distance moved", "Size vs Distance", "Step 1: Define point object. Step 2: Compare size with displacement. Step 3: If size is negligible it is point object."),
    ("Rectilinear motion refers to motion along a?", "Circular path", "Straight line", "Parabolic path", "Elliptical path", "Straight line", "Recti means straight", "Step 1: Motion in 1D is rectilinear. Step 2: It occurs along a straight line path."),
    ("Distance is a?", "Vector quantity", "Scalar quantity", "Tensor quantity", "Relative quantity", "Scalar quantity", "Distance has no direction", "Step 1: Scalars have magnitude only. Step 2: Distance is total path length. Step 3: Direction is not involved."),
    ("Displacement is a?", "Vector quantity", "Scalar quantity", "Tensor quantity", "Dimensionless quantity", "Vector quantity", "Displacement has direction", "Step 1: Vectors have magnitude and direction. Step 2: Displacement is shortest path between two points.")
]

for i, q in enumerate(base_questions):
    questions.append(q)

# 11-20: Path calculations (Easy)
for i in range(11, 21):
    r = i + 5
    dist = round(math.pi * r, 2)
    disp = 2 * r
    questions.append((
        f"An object moves along a semi-circular path of radius {r} m. Find its distance and displacement.",
        f"{dist} m and {disp} m", f"{disp} m and {dist} m", f"{round(2*math.pi*r, 2)} m and 0 m", f"{dist} m and {r} m",
        f"{dist} m and {disp} m", "Distance is path length and displacement is shortest path",
        f"Step 1: Distance = half circumference = π × r = {dist}. Step 2: Displacement = diameter = 2 × r = {disp}."
    ))

# 21-30: Displacement in 2D (Easy)
for i in range(21, 31):
    x = i - 15
    y = i - 16
    disp = round(math.sqrt(x**2 + y**2), 2)
    questions.append((
        f"A person walks {x} m East and then {y} m North. Find the magnitude of displacement.",
        f"{x+y} m", f"{disp} m", f"{x} m", f"{y} m",
        f"{disp} m", "Use Pythagoras theorem",
        f"Step 1: Draw right triangle with sides {x} and {y}. Step 2: Disp = √({x}² + {y}²). Step 3: Calculate √({x**2} + {y**2}) = {disp}."
    ))

# 31-40: Speed and Velocity Basics (Easy)
base_speed = [
    ("The ratio of total distance to total time is called?", "Average Velocity", "Average Speed", "Instantaneous Speed", "Uniform Velocity", "Average Speed", "Total distance / Total time", "Step 1: Recall definition of speed. Step 2: Total path over total time is the average speed."),
    ("Which of the following is a vector quantity?", "Speed", "Distance", "Velocity", "Time", "Velocity", "Velocity has direction", "Step 1: Speed and distance are scalars. Step 2: Time is scalar. Step 3: Velocity is displacement per time which is vector."),
    ("Uniform velocity means the body covers?", "Equal distance in equal time", "Equal displacement in equal time", "Variable displacement in equal time", "Equal distance in variable time", "Equal displacement in equal time", "Velocity is vector", "Step 1: Velocity includes direction. Step 2: Uniform means constant magnitude and direction. Step 3: Equal displacement in equal time."),
    ("The speedometer of a car measures?", "Average Speed", "Instantaneous Speed", "Average Velocity", "Instantaneous Velocity", "Instantaneous Speed", "Speed at a moment", "Step 1: Speedometer shows speed at that instant. Step 2: It does not give average over trip."),
    ("When can distance and displacement be equal?", "When moving in a circle", "When moving in a straight line without returning", "When moving in a parabola", "Never", "When moving in a straight line without returning", "Shortest path vs path length", "Step 1: Displacement is shortest path. Step 2: Distance is actual path. Step 3: They align in one-way straight motion.")
]
for q in base_speed:
    questions.append(q)

for i in range(36, 41):
    d = i * 10 + 7
    t = i - 20
    s = round(d/t, 2)
    questions.append((
        f"A car travels {d} m in {t} s. What is its average speed?",
        f"{s} ms⁻¹", f"{round(s*2, 2)} ms⁻¹", f"{round(s/2, 2)} ms⁻¹", f"{round(s+10, 2)} ms⁻¹",
        f"{s} ms⁻¹", "Speed = distance / time",
        f"Step 1: Total distance = {d}. Step 2: Total time = {t}. Step 3: Speed = {d}/{t} = {s}."
    ))

# 41-50: Graphs (Medium)
base_graphs = [
    ("The slope of a displacement-time graph gives?", "Distance", "Speed", "Velocity", "Acceleration", "Velocity", "v = ds/dt", "Step 1: Slope is dy/dx. Step 2: Here it is ds/dt. Step 3: ds/dt is velocity."),
    ("The slope of a velocity-time graph gives?", "Displacement", "Acceleration", "Force", "Momentum", "Acceleration", "a = dv/dt", "Step 1: Slope is dy/dx. Step 2: Here it is dv/dt. Step 3: dv/dt is acceleration."),
    ("The area under a velocity-time graph represents?", "Acceleration", "Distance", "Displacement", "Speed", "Displacement", "Integral of v dt", "Step 1: Area is integral of y dx. Step 2: Here it is integral of v dt. Step 3: This equals displacement."),
    ("A horizontal line in a velocity-time graph means?", "Zero velocity", "Constant acceleration", "Zero acceleration", "Uniform motion", "Zero acceleration", "Slope is zero", "Step 1: Slope of v-t is acceleration. Step 2: Horizontal line has zero slope. Step 3: Acceleration = 0."),
    ("A parabolic curve in a displacement-time graph indicates?", "Uniform velocity", "Uniform acceleration", "Variable acceleration", "Rest", "Uniform acceleration", "s is proportional to t²", "Step 1: For uniform a  s = ut + 0.5at². Step 2: This is a quadratic in t. Step 3: Graph is a parabola.")
]
for q in base_graphs:
    questions.append(q)

for i in range(46, 51):
    b = i - 30
    h = i - 25
    area = round(0.5 * b * h, 2)
    questions.append((
        f"In a v-t graph  a triangle is formed with base {b} s and height {h} ms⁻¹. What is the displacement?",
        f"{area} m", f"{round(b*h, 2)} m", f"{round(h/b, 2)} m", f"{round(area/2, 2)} m",
        f"{area} m", "Area = 0.5 × base × height",
        f"Step 1: Displacement is area under v-t graph. Step 2: Area = 0.5 × {b} × {h}. Step 3: Area = {area}."
    ))

# 51-60: Relative Motion (Medium)
for i in range(51, 56):
    v1 = i + 10
    v2 = i - 10
    v_rel = v1 - v2
    questions.append((
        f"Car A moves at {v1} ms⁻¹ and Car B moves at {v2} ms⁻¹ in the same direction. What is the velocity of A relative to B?",
        f"{v_rel} ms⁻¹", f"{v1+v2} ms⁻¹", f"{v1} ms⁻¹", f"{v2} ms⁻¹",
        f"{v_rel} ms⁻¹", "Vab = Va - Vb",
        f"Step 1: Same direction means subtract. Step 2: {v1} - {v2} = {v_rel}."
    ))

for i in range(56, 61):
    v1 = i - 40
    v2 = i - 45
    v_rel = v1 + v2
    questions.append((
        f"Two trains are moving towards each other with speeds {v1} ms⁻¹ and {v2} ms⁻¹. What is their relative speed of approach?",
        f"{v_rel} ms⁻¹", f"{abs(v1-v2)} ms⁻¹", f"{v1} ms⁻¹", f"{v2} ms⁻¹",
        f"{v_rel} ms⁻¹", "Opposite direction means add",
        f"Step 1: Opposite directions. Step 2: Relative speed = v1 + v2. Step 3: {v1} + {v2} = {v_rel}."
    ))

# 61-70: Equations of Motion (Medium)
for i in range(61, 66):
    u = 0
    a = i - 55
    t = i - 58
    dist = round(u*t + 0.5 * a * t**2, 2)
    questions.append((
        f"A body starts from rest and moves with acceleration {a} ms⁻². How much distance does it cover in {t} s?",
        f"{dist} m", f"{round(a*t, 2)} m", f"{round(dist/2, 2)} m", f"{round(dist*2, 2)} m",
        f"{dist} m", "s = ut + 0.5at²",
        f"Step 1: u=0  a={a}  t={t}. Step 2: s = 0 + 0.5 × {a} × {t}². Step 3: s = 0.5 × {a} × {t**2} = {dist}."
    ))

for i in range(66, 71):
    u = i - 50
    a = 2
    s_val = i
    v_final = round(math.sqrt(u**2 + 2*a*s_val), 2)
    questions.append((
        f"A car with initial velocity {u} ms⁻¹ accelerates at {a} ms⁻² over {s_val} m. Find final velocity.",
        f"{v_final} ms⁻¹", f"{round(u**2 + 2*a*s_val, 2)} ms⁻¹", f"{round(u+a*s_val, 2)} ms⁻¹", f"{u} ms⁻¹",
        f"{v_final} ms⁻¹", "v² = u² + 2as",
        f"Step 1: v² = {u}² + 2 × {a} × {s_val}. Step 2: v² = {u**2} + {2*a*s_val} = {u**2 + 2*a*s_val}. Step 3: v = √({u**2 + 2*a*s_val}) = {v_final}."
    ))

# 71-80: snth and Gravity (Medium)
for i in range(71, 76):
    u = i - 60
    a = 4
    n = i - 66
    snth = round(u + (a/2)*(2*n - 1), 2)
    questions.append((
        f"A particle starts with {u} ms⁻¹ and accelerates at {a} ms⁻². Find distance in the {n}th second.",
        f"{snth} m", f"{round(u+a*n, 2)} m", f"{round(snth-2, 2)} m", f"{round(snth/2, 2)} m",
        f"{snth} m", "snth = u + a/2(2n-1)",
        f"Step 1: formula snth = u + (a/2)(2n-1). Step 2: u={u}  a={a}  n={n}. Step 3: sn = {u} + ({a}/2)(2 × {n}-1) = {u} + {a/2} × {2*n-1} = {snth}."
    ))

for i in range(76, 81):
    h = i - 30
    g = 9.8
    t = round(math.sqrt(2*h/g), 2)
    questions.append((
        f"A stone is dropped from a tower of height {h} m. How long does it take to reach the ground? (g=9.8)",
        f"{t} s", f"{round(t*2, 2)} s", f"{round(2*h/g, 2)} s", f"{round(h/g, 2)} s",
        f"{t} s", "t = √(2h/g)",
        f"Step 1: u=0  a=g=9.8. Step 2: h = 0.5 × g × t². Step 3: t = √(2 × {h} / 9.8) = {t}."
    ))

# 81-90: Advanced Gravity and Horizontal Projectiles (Hard)
for i in range(81, 86):
    u = i - 50
    g = 9.8
    h_max = round(u**2 / (2*g), 2)
    questions.append((
        f"A ball is thrown vertically upwards with velocity {u} ms⁻¹. What is the maximum height attained? (g=9.8)",
        f"{h_max} m", f"{round(h_max*2, 2)} m", f"{round(u/g, 2)} m", f"{round(u**2/g, 2)} m",
        f"{h_max} m", "H = u² / 2g",
        f"Step 1: At max height v=0. Step 2: v² = u² - 2gh. Step 3: h = u² / 2g = {u}² / (2 × 9.8) = {h_max}."
    ))

for i in range(86, 91):
    u = i - 60
    h = i + 10
    g = 9.8
    t = math.sqrt(2*h/g)
    r_val = round(u * t, 2)
    questions.append((
        f"An airplane flying horizontally at {u} ms⁻¹ at a height of {h} m drops a package. Find the horizontal range.",
        f"{r_val} m", f"{round(u*h, 2)} m", f"{round(r_val*2, 2)} m", f"{h} m",
        f"{r_val} m", "R = u × √(2h/g)",
        f"Step 1: Time to fall t = √(2 × {h} / 9.8) = {round(t, 2)}. Step 2: Range R = u × t = {u} × {round(t, 2)} = {r_val}."
    ))

# 91-100: Oblique Projectiles and 2D Relative (Hard)
for i in range(91, 96):
    u = i - 60
    theta = 30
    g = 9.8
    sin_theta = 0.5
    t_flight = round(2 * u * sin_theta / g, 2)
    questions.append((
        f"A projectile is fired with velocity {u} ms⁻¹ at {theta}° to horizontal. Find Time of Flight.",
        f"{t_flight} s", f"{round(t_flight/2, 2)} s", f"{round(t_flight*2, 2)} s", f"{round(u/g, 2)} s",
        f"{t_flight} s", "T = 2u sin θ / g",
        f"Step 1: sin({theta}) = {sin_theta}. Step 2: T = 2 × {u} × {sin_theta} / 9.8. Step 3: T = {u} / 9.8 = {t_flight}."
    ))

base_hard = [
    ("What is the angle of projection for which the horizontal range and maximum height are equal?", "45°", "θ = tan⁻¹(4)", "60°", "30°", "θ = tan⁻¹(4)", "Set R = H", "Step 1: R = (u² sin 2θ)/g and H = (u² sin² θ)/2g. Step 2: (2 sin θ cos θ)/g = (sin² θ)/2g. Step 3: 2 cos θ = (sin θ)/2. Step 4: tan θ = 4."),
    ("Two bodies A and B move with same speed 10 ms⁻¹ in perpendicular directions. Find the relative velocity of A with respect to B.", "14.14 ms⁻¹", "20 ms⁻¹", "0 ms⁻¹", "10 ms⁻¹", "14.14 ms⁻¹", "Vab = √(Va² + Vb²)", "Step 1: Vab = √(Va² + Vb² - 2VaVb cos 90). Step 2: cos 90 = 0. Step 3: Vab = √(100 + 100) = √200 = 14.14."),
    ("The maximum range of a projectile is 100 m. What is its maximum height attained at that angle?", "25 m", "50 m", "100 m", "200 m", "25 m", "H = R tan θ / 4", "Step 1: Max range at 45°. Step 2: H = R tan(45) / 4. Step 3: H = 100 × 1 / 4 = 25."),
    ("A projectile is launched at 45° with velocity V. At the highest point  its velocity is?", "V", "0", "V / √2", "V / 2", "V / √2", "Horizontal component remains", "Step 1: Vertical velocity at peak is zero. Step 2: Horizontal velocity is V cos 45. Step 3: V cos 45 = V / √2."),
    ("The trajectory of a projectile is a parabola. This is true if we neglect?", "Gravity", "Air resistance", "Mass", "Initial velocity", "Air resistance", "Parabola is ideal", "Step 1: Parabolic path assumes constant g and no air drag. Step 2: If air resistance is considered  it is not a perfect parabola.")
]
for q in base_hard:
    questions.append(q)

# CSV Output
print("id,topic,topic_unique,question,answer1,answer2,answer3,answer4,correct_answer,hint,explaination,difficulty_level,resources,rating")
resources = [
    "https://www.youtube.com/watch?v=R_fPjH83A4A",
    "https://www.youtube.com/watch?v=4as_N48v6pM",
    "https://www.youtube.com/watch?v=S0vH9qB6XyU"
]

for i in range(100):
    id = i + 1
    q_data = list(questions[i])
    # Apply symbol replacements
    for j in range(len(q_data)):
        q_data[j] = replace_symbols(q_data[j])
    
    diff = get_difficulty(id)
    res = resources[i % 3]
    rating = 4
    
    # id,topic,topic_unique,question,answer1,answer2,answer3,answer4,correct_answer,hint,explaination,difficulty_level,resources,rating
    row = f"{id},Kinematics,neb_kinematics,{q_data[0]},{q_data[1]},{q_data[2]},{q_data[3]},{q_data[4]},{q_data[5]},{q_data[6]},{q_data[7]},{diff},{res},{rating}"
    print(row)
