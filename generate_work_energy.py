import random
import math

id_counter = 1
questions = []

def clean(text):
    return str(text).replace(",", ";")

def add_q(q, a1, a2, a3, a4, ca, hint, exp, diff, res):
    global id_counter
    questions.append([
        id_counter,
        "Work Energy and Power",
        "neb_work_energy",
        clean(q),
        clean(a1),
        clean(a2),
        clean(a3),
        clean(a4),
        clean(ca),
        clean(hint),
        clean(exp),
        diff,
        clean(res),
        3
    ])
    id_counter += 1

res_list = [
    "https://www.youtube.com/watch?v=2AL_XasUme0", # Khan Academy
    "https://www.youtube.com/watch?v=w4QFJbaS898", # Physics Wallah
    "https://www.youtube.com/watch?v=hG76p8vK6y4", # Organic Chemistry Tutor (Physics)
    "https://www.youtube.com/watch?v=pD7_v0P4rDk"  # Crash Course
]

# --- 40 EASY (Difficulty 2) ---
# Units and Dimensions
add_q("What is the SI unit of work?", "Newton", "Watt", "Joule", "Pascal", "Joule", "1 J = 1 Nm", "Work is defined as Force × displacement. Its SI unit is Joule (J).", 2, res_list[0])
add_q("The dimensional formula for energy is same as that of:", "Force", "Power", "Work", "Momentum", "Work", "Energy and Work have same units", "Both Work and Energy have the dimensional formula [ML²T⁻²].", 2, res_list[1])
add_q("Which of the following is a scalar quantity?", "Force", "Work", "Acceleration", "Momentum", "Work", "Work is a dot product", "Work is the dot product of force and displacement vectors; hence it is a scalar quantity.", 2, res_list[2])
add_q("1 Horsepower (HP) is equal to how many Watts?", "746 W", "1000 W", "550 W", "735 W", "746 W", "Standard conversion", "1 HP is defined as 746 Watts in the British system.", 2, res_list[3])
add_q("The capacity to do work is called:", "Power", "Force", "Energy", "Momentum", "Energy", "Definition of energy", "Energy is defined as the capacity or ability of a body to do work.", 2, res_list[0])
add_q("Work done by a force is zero if the angle θ between force and displacement is:", "0°", "45°", "90°", "180°", "90°", "cos 90° = 0", "W = Fd cos θ. If θ = 90°; cos 90° = 0; so W = 0.", 2, res_list[1])
add_q("A body of mass m is moving with velocity v. Its kinetic energy is given by:", "mv", "mv²", "½mv²", "mgh", "½mv²", "Standard formula", "Kinetic Energy (K.E.) is the energy possessed by a body due to its motion; K.E. = ½mv².", 2, res_list[2])
add_q("Gravitational potential energy of a body of mass m at height h is:", "½mv²", "mgh", "mg/h", "½mgh", "mgh", "Energy due to position", "P.E. = mass × gravity × height = mgh.", 2, res_list[3])
add_q("The area under Force-displacement (F-x) graph represents:", "Acceleration", "Impulse", "Work done", "Power", "Work done", "Integration of F dx", "The area under the F-x curve gives the total work done by the force.", 2, res_list[0])
add_q("If a body is moving in a circular path; the work done by centripetal force is:", "Positive", "Negative", "Zero", "Infinite", "Zero", "Force is perpendicular to motion", "Centripetal force is always perpendicular to the displacement (θ = 90°); so W = 0.", 2, res_list[1])

for i in range(11, 41):
    mass = random.randint(2, 20)
    vel = random.randint(2, 10)
    ke = 0.5 * mass * vel * vel
    if i % 3 == 0:
        add_q(f"Calculate the kinetic energy of a {mass} kg object moving at {vel} ms⁻¹.", f"{ke} J", f"{ke*2} J", f"{mass*vel} J", f"{ke/2} J", f"{ke} J", "Use ½mv²", f"Step 1: K.E. = ½mv². Step 2: K.E. = ½ × {mass} × {vel}² = {ke} J.", 2, res_list[2])
    elif i % 3 == 1:
        h = random.randint(5, 50)
        pe = mass * 9.8 * h
        add_q(f"A {mass} kg mass is lifted to a height of {h} m. Find its potential energy (g = 9.8 ms⁻²).", f"{round(pe,1)} J", f"{round(pe*1.1,1)} J", f"{round(pe*0.9,1)} J", f"{mass*h} J", f"{round(pe,1)} J", "Use P.E. = mgh", f"Step 1: P.E. = mgh. Step 2: P.E. = {mass} × 9.8 × {h} = {round(pe,1)} J.", 2, res_list[3])
    else:
        force = random.randint(10, 100)
        dist = random.randint(2, 20)
        work = force * dist
        add_q(f"How much work is done by a force of {force} N in displacing an object by {dist} m in its direction?", f"{work} J", f"{work+10} J", f"{force/dist} J", f"{work*2} J", f"{work} J", "Work = F × d", f"Step 1: W = Fd cos θ. Step 2: Since θ = 0°; W = {force} × {dist} = {work} J.", 2, res_list[0])

# --- 40 MEDIUM (Difficulty 5) ---
add_q("The relation between Kinetic Energy (E) and Momentum (p) is:", "E = p/2m", "E = p²/2m", "E = 2m/p²", "E = √(2mp)", "E = p²/2m", "p = mv; E = ½mv²", "E = ½mv² = (mv)² / 2m = p²/2m.", 5, res_list[1])
add_q("If the momentum of a body is doubled; its kinetic energy becomes:", "Two times", "Four times", "Half", "Eight times", "Four times", "E ∝ p²", "Since E = p²/2m; if p is doubled (2p); E becomes (2p)²/2m = 4(p²/2m); which is 4 times.", 5, res_list[2])
add_q("Work done by a variable force F = kx² from x=0 to x=L is:", "kL²", "kL³/3", "kL³/2", "2kL", "kL³/3", "Integrate F dx", "W = ∫ F dx = ∫ kx² dx from 0 to L = [kx³/3] = kL³/3.", 5, res_list[3])
add_q("A pump lifts 100 kg of water to a height of 10 m in 10 s. The power of the pump is (g = 10 ms⁻²):", "100 W", "1000 W", "10 kW", "500 W", "1000 W", "Power = mgh/t", "Step 1: Work = mgh = 100 × 10 × 10 = 10000 J. Step 2: Power = Work/time = 10000/10 = 1000 W.", 5, res_list[0])
add_q("Work-Energy theorem states that work done by all forces on a particle is equal to:", "Change in P.E.", "Change in K.E.", "Total Energy", "Change in Momentum", "Change in K.E.", "W = ΔK.E.", "According to work-energy theorem; work done by the resultant force equals the change in kinetic energy: W = ½mv² - ½mu².", 5, res_list[1])
add_q("A body of mass 2 kg falls from a height of 20 m. Its K.E. just before hitting the ground is (g = 10 ms⁻²):", "200 J", "400 J", "20 J", "40 J", "400 J", "Loss in P.E. = Gain in K.E.", "P.E. at top = mgh = 2 × 10 × 20 = 400 J. This entire P.E. converts to K.E. at the bottom.", 5, res_list[2])
add_q("If a machine does 500 J of useful work for every 1000 J of energy supplied; its efficiency is:", "25%", "50%", "75%", "100%", "50%", "Efficiency = Output/Input × 100%", "Efficiency η = (Useful Work / Total Energy) × 100 = (500/1000) × 100 = 50%.", 5, res_list[3])
add_q("The power of a motor is 2 HP. It can lift a load of 74.6 kg to a height of 10 m in:", "1 s", "5 s", "10 s", "2 s", "5 s", "P = mgh/t", "Step 1: P = 2 × 746 = 1492 W. Step 2: Work = mgh = 74.6 × 10 × 10 = 7460 J. Step 3: t = W/P = 7460 / 1492 = 5 s.", 5, res_list[0])

for i in range(49, 81):
    m = random.randint(1, 5)
    u = random.randint(0, 5)
    v = u + random.randint(5, 10)
    w_done = 0.5 * m * (v*v - u*u)
    if i % 2 == 0:
        add_q(f"Find the work done to increase the velocity of a {m} kg object from {u} ms⁻¹ to {v} ms⁻¹.", f"{w_done} J", f"{w_done*1.5} J", f"{m*(v-u)} J", f"{w_done/2} J", f"{w_done} J", "W = ΔK.E.", f"Step 1: W = ½m(v² - u²). Step 2: W = ½ × {m} × ({v}² - {u}²) = {w_done} J.", 5, res_list[1])
    else:
        f_val = random.randint(10, 50)
        v_val = random.randint(2, 20)
        p_val = f_val * v_val
        add_q(f"A force of {f_val} N is applied on a body moving with a constant velocity of {v_val} ms⁻¹. The power is:", f"{p_val} W", f"{f_val/v_val} W", f"{p_val*2} W", f"{p_val+10} W", f"{p_val} W", "Power = F · v", f"Step 1: P = Fv cos θ. Step 2: Constant velocity implies θ = 0°. Step 3: P = {f_val} × {v_val} = {p_val} W.", 5, res_list[2])

# --- 20 HARD (Difficulty 9) ---
add_q("If the kinetic energy of a body increases by 300%; its momentum increases by:", "100%", "200%", "300%", "400%", "100%", "p ∝ √E", "Step 1: E2 = E1 + 3E1 = 4E1. Step 2: p2/p1 = √(E2/E1) = √4 = 2. Step 3: % change in p = (2-1) × 100 = 100%.", 9, res_list[3])
add_q("A force F = (2 + 3x) N acts on a particle. Work done by this force from x = 0 to x = 2 m is:", "4 J", "10 J", "8 J", "12 J", "10 J", "Integrate F dx", "W = ∫(2 + 3x) dx = [2x + 1.5x²] from 0 to 2 = (2×2 + 1.5×2²) = 4 + 6 = 10 J.", 9, res_list[0])
add_q("A bullet of mass 10g is fired with velocity 100 ms⁻¹ into a wooden block. If it penetrates 5 cm; the average resistive force is:", "100 N", "1000 N", "500 N", "2000 N", "1000 N", "W = ΔK.E.", "Step 1: ΔK.E. = ½ × 0.01 × (100)² = 50 J. Step 2: W = F × d = F × 0.05. Step 3: F = 50 / 0.05 = 1000 N.", 9, res_list[1])
add_q("A spring of spring constant k is compressed by x. The work done by external agent is:", "kx", "kx²", "½kx²", "-½kx²", "½kx²", "Elastic potential energy", "Work done against spring force = ΔP.E. = ½kx².", 9, res_list[2])
add_q("Two bodies of masses m₁ and m₂ have equal kinetic energies. The ratio of their momenta p₁:p₂ is:", "m₁:m₂", "m₂:m₁", "√m₁:√m₂", "m₁²:m₂²", "√m₁:√m₂", "p = √(2mE)", "p₁ = √(2m₁E) and p₂ = √(2m₂E). Ratio p₁/p₂ = √(m₁/m₂).", 9, res_list[3])
add_q("A engine pumps water at a rate of 10 kg/s through a pipe. If the velocity of water is 5 ms⁻¹; the power of the engine is:", "125 W", "250 W", "50 W", "100 W", "125 W", "Power = ½(dm/dt)v²", "Power = rate of K.E. production = ½ × (dm/dt) × v² = ½ × 10 × 5² = 125 W.", 9, res_list[0])
add_q("The potential energy of a conservative system is U = ax² - bx. The force acting on the system is:", "b - 2ax", "2ax - b", "ax - b", "b - ax", "b - 2ax", "F = -dU/dx", "F = -d/dx (ax² - bx) = -(2ax - b) = b - 2ax.", 9, res_list[1])
add_q("A 100% efficient machine lifts 100 kg to 10m in 5s. If efficiency drops to 50%; time taken for same work is:", "2.5 s", "5 s", "10 s", "20 s", "10 s", "P_out = η P_in", "Lower efficiency means it takes more time to deliver the same useful work. η1/η2 = t2/t1 => 100/50 = t2/5 => t2 = 10 s.", 9, res_list[2])

for i in range(89, 101):
    m_val = random.randint(10, 50)
    h_val = random.randint(5, 20)
    eff = random.choice([50, 80, 40])
    total_e = (m_val * 10 * h_val) / (eff / 100.0)
    add_q(f"A machine lifts {m_val} kg to {h_val} m. If its efficiency is {eff}%; calculate the total energy input (g=10 ms⁻²).", f"{total_e} J", f"{total_e*0.5} J", f"{total_e*1.5} J", f"{m_val*10*h_val} J", f"{total_e} J", "Input = Output / Efficiency", f"Step 1: Useful Work = mgh = {m_val} × 10 × {h_val} = {m_val*10*h_val} J. Step 2: Energy Input = Output / {eff/100.0} = {total_e} J.", 9, res_list[3])

# Output the CSV content
print("id,topic,topic_unique,question,answer1,answer2,answer3,answer4,correct_answer,hint,explaination,difficulty_level,resources,rating")
for q in questions:
    print(",".join(map(str, q)))
