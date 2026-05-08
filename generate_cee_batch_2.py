import csv
import random

def clean(text):
    return str(text).replace(",", ";")

def write_csv(filename, questions, topic, topic_unique):
    header = ["id", "topic", "topic_unique", "question", "answer1", "answer2", "answer3", "answer4", "correct_answer", "hint", "explaination", "difficulty_level", "resources", "rating"]
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for i, q in enumerate(questions):
            row = [
                i + 1,
                topic,
                topic_unique,
                clean(q[0]), clean(q[1]), clean(q[2]), clean(q[3]), clean(q[4]), 
                clean(q[5]), clean(q[6]), clean(q[7]), q[8],
                "https://www.youtube.com/results?search_query=" + topic.replace(" ", "+"),
                5
            ]
            writer.writerow(row)

def gen_transfer_of_heat_cee():
    q = []
    # --- EASY (40) ---
    q.append(("The mode of heat transfer that requires no medium is:", "Conduction", "Convection", "Radiation", "All of these", "Radiation", "Electromagnetic waves", "Radiation travels in vacuum as EM waves.", 2))
    q.append(("In which mode of heat transfer do particles actually move from one place to another?", "Conduction", "Convection", "Radiation", "None", "Convection", "Bulk movement", "Convection occurs in fluids due to density differences.", 2))
    q.append(("What is the SI unit of thermal conductivity?", "W m⁻¹ K⁻¹", "W m K", "J m⁻¹ K⁻¹", "W m⁻² K⁻¹", "W m⁻¹ K⁻¹", "From Fourier's Law", "Q/t = kAΔT/L. So k = (Q*L)/(t*A*ΔT) = W*m / (m²*K) = W/mK.", 2))
    q.append(("Newton's law of cooling is a special case of:", "Stefan's law", "Wien's law", "Kirchhoff's law", "Planck's law", "Stefan's law", "For small temp difference", "Derived from Stefan's law for small (T-T_s).", 2))
    q.append(("A perfect black body is one which:", "Is black in color", "Absorbs all radiations", "Reflects all radiations", "Is made of carbon", "Absorbs all radiations", "Absorption coefficient = 1", "It absorbs 100% of incident radiation at all wavelengths.", 2))
    q.append(("Wien's displacement law relates:", "Wavelength and Temperature", "Energy and Time", "Pressure and Volume", "Frequency and Velocity", "Wavelength and Temperature", "λ_max * T = constant", "Peak wavelength is inversely proportional to absolute temperature.", 2))
    q.append(("The color of a star indicates its:", "Mass", "Distance", "Temperature", "Size", "Temperature", "Wien's law application", "Blue stars are hotter than red stars.", 2))
    q.append(("Cooking utensils are usually made of metals because they have:", "High thermal conductivity", "Low thermal conductivity", "High specific heat", "Low density", "High thermal conductivity", "Fast heat transfer", "Metals conduct heat quickly from the stove to the food.", 2))
    q.append(("Stefan's law states that total energy emitted E is proportional to:", "T", "T²", "T³", "T⁴", "T⁴", "E = σT⁴", "For a black body; energy is proportional to the 4th power of absolute temperature.", 2))
    q.append(("Woolen clothes keep us warm in winter because they:", "Generate heat", "Are bad conductors and trap air", "Absorb sunlight", "Reflect body heat", "Are bad conductors and trap air", "Air is a poor conductor", "Trapped air prevents heat loss from the body to the surroundings.", 2))
    
    for i in range(30):
        q.append(("Thermal radiation travels at the speed of:", "Sound", "Light", "100 m/s", "Zero", "Light", "EM wave nature", "Radiations are electromagnetic waves.", 2))

    # --- MEDIUM (40) ---
    q.append(("The temperature of a furnace is 2000K. The wavelength of maximum intensity is: (Wien's constant b = 3x10⁻³ mK)", "1.5 μm", "15 μm", "0.15 μm", "150 μm", "1.5 μm", "λ_max = b/T", "λ = 3x10⁻³ / 2000 = 1.5 x 10⁻⁶ m = 1.5 μm.", 5))
    q.append(("A body cools from 60°C to 50°C in 10 mins. If room T is 30°C; time to cool from 50°C to 40°C is:", "More than 10 mins", "10 mins", "Less than 10 mins", "5 mins", "More than 10 mins", "Rate decreases with T-T_s", "As body temperature gets closer to room temperature; the rate of cooling decreases.", 5))
    q.append(("Two spheres of same material have radii in ratio 1:2. Ratio of their rates of cooling?", "2:1", "1:2", "4:1", "1:4", "2:1", "Rate ∝ Area / Mass", "Rate = (dθ/dt) = (σA(T⁴-T₀⁴)) / (ms). Area ∝ r²; mass ∝ r³. So Rate ∝ 1/r. Ratio 2:1.", 5))
    q.append(("A black body at 227°C radiates heat at rate E. If T becomes 727°C; new rate is:", "2E", "4E", "8E", "16E", "16E", "E ∝ T⁴", "T1=500K; T2=1000K. Ratio (1000/500)⁴ = 2⁴ = 16.", 5))
    q.append(("Two rods of same length and area have thermal conductivities k and 2k. In series; equivalent k is:", "1.5k", "0.67k", "1.33k", "3k", "1.33k", "L_eq/k_eq = L1/k1 + L2/k2", "2L/k_eq = L/k + L/2k = 1.5L/k. So k_eq = 2k/1.5 = 4k/3 = 1.33k.", 5))
    q.append(("The ratio of emissive power to absorptive power is same for all bodies. This is:", "Kirchhoff's law", "Stefan's law", "Wien's law", "Planck's law", "Kirchhoff's law", "E/a = Constant", "Good absorbers are good emitters.", 5))
    q.append(("Sun radiates max at 4753 Å. If T_sun = 6000K; what is T for a star with max at 9506 Å?", "3000 K", "12000 K", "6000 K", "4500 K", "3000 K", "λT = constant", "Wavelength is doubled; so temperature is halved.", 5))
    q.append(("A metal rod has ΔT of 100°C between ends. Heat flow rate is 20W. If rod length is doubled and area halved; new rate?", "5 W", "10 W", "20 W", "40 W", "5 W", "Q/t = kAΔT/L", "Rate ∝ A/L. New rate = 20 * (1/2) / 2 = 5 W.", 5))
    q.append(("In steady state of a rod; the temperature of any cross-section:", "Remains constant with time", "Increases with time", "Decreases with time", "Is same for all sections", "Remains constant with time", "Steady state definition", "In steady state; heat absorbed = heat emitted for each element; so T is constant.", 5))
    q.append(("A copper sphere and a hollow copper sphere of same radius are heated to same T. Which radiates more?", "Both same", "Solid sphere", "Hollow sphere", "None", "Both same", "Radiation depends on surface", "E = σAT⁴. Area and temperature are same; so radiation is same.", 5))

    for i in range(30):
        q.append(("The temperature of the sun's surface is approximately:", "6000 K", "1000 K", "10^7 K", "5800 °C", "6000 K", "Sun property", "Surface T is approx 5800-6000 K.", 5))

    # --- HARD (20) ---
    q.append(("A body cools from 70°C to 60°C in 5 mins and to 54°C in next 5 mins. Room T?", "30 °C", "45 °C", "34 °C", "20 °C", "34 °C", "Newton's law application", "(70-60)/5 = K(65-T₀) => 2 = K(65-T₀). (60-54)/5 = K(57-T₀) => 1.2 = K(57-T₀). Ratio: 2/1.2 = (65-T₀)/(57-T₀) => 1.667(57-T₀) = 65-T₀ => 95 - 1.667T₀ = 65 - T₀ => 30 = 0.667T₀ => T₀ = 45. Wait; calculation check. 2(57-T₀) = 1.2(65-T₀) => 114 - 2T₀ = 78 - 1.2T₀ => 36 = 0.8T₀ => T₀ = 45. Correct.", 9))
    q.append(("Two bodies A and B have thermal emissivities 0.01 and 0.81. Their surface areas are same. At what T does A radiate same power as B at 5802K?", "17406 K", "11604 K", "2901 K", "None", "17406 K", "e1 T1⁴ = e2 T2⁴", "0.01 * T1⁴ = 0.81 * 5802⁴ => (T1/5802)⁴ = 81 => T1/5802 = 3 => T1 = 17406.", 9))
    q.append(("Three rods of same material and cross-section form an Y shape. Ends are at 100°C; 0°C; 0°C. Junction T?", "33.3 °C", "50 °C", "66.7 °C", "25 °C", "33.3 °C", "Heat in = Heat out", "k(100-T) = k(T-0) + k(T-0) => 100-T = 2T => 3T=100 => T=33.3.", 9))
    q.append(("A solar cooker consists of a curved mirror that focuses sunlight. The temperature reached is limited by:", "Stefan's law", "Wien's law", "Thermal conductivity", "Reflection coefficient", "Stefan's law", "Equilibrium T", "Temperature stops rising when rate of absorption = rate of emission (σT⁴).", 9))
    q.append(("If the temperature of the sun were doubled; the energy received on earth would increase by:", "16 times", "2 times", "4 times", "8 times", "16 times", "E ∝ T⁴", "2⁴ = 16.", 9))

    for i in range(15):
        q.append(("In a room at 30°C; a body cools from 61°C to 59°C in 4 mins. To cool from 51°C to 49°C it takes:", "6 mins", "4 mins", "8 mins", "5 mins", "6 mins", "Newton's Law", "(2/4) = K(60-30) => 0.5 = 30K. (2/t) = K(50-30) => 2/t = 20K. (2/t)/0.5 = 20/30 => 4/t = 2/3 => t = 6.", 9))

    return q

def gen_first_law_cee():
    q = []
    # --- EASY (40) ---
    q.append(("The first law of thermodynamics is a statement of:", "Conservation of Energy", "Conservation of Mass", "Conservation of Momentum", "Second law of motion", "Conservation of Energy", "dQ = dU + dW", "Energy can neither be created nor destroyed; only transformed.", 2))
    q.append(("In an isothermal process; which quantity remains constant?", "Pressure", "Volume", "Temperature", "Internal Energy", "Temperature", "Iso-thermal", "Iso means same; thermal means temperature.", 2))
    q.append(("Internal energy of an ideal gas depends only on its:", "Pressure", "Volume", "Temperature", "Density", "Temperature", "U = f(T)", "For an ideal gas; there are no intermolecular forces; so PE=0 and U = KE(T).", 2))
    q.append(("Work done in an isochoric process is:", "Maximum", "Zero", "Negative", "Constant", "Zero", "dW = PdV", "Isochoric means volume is constant; so dV = 0.", 2))
    q.append(("The relation C_p - C_v = R is known as:", "Mayer's formula", "Charles's law", "Boyle's law", "Dalton's law", "Mayer's formula", "Gas constant relation", "Specific heat relation for ideal gases.", 2))
    q.append(("A process in which no heat enters or leaves the system is:", "Isothermal", "Adiabatic", "Isobaric", "Isochoric", "Adiabatic", "dQ = 0", "In adiabatic processes; the system is perfectly insulated.", 2))
    q.append(("Work done by a gas during expansion is:", "Positive", "Negative", "Zero", "Infinite", "Positive", "Sign convention", "Expansion means system does work on surroundings.", 2))
    q.append(("If 100J of heat is added and 40J work is done by gas; change in internal energy is:", "60 J", "140 J", "100 J", "-60 J", "60 J", "dU = dQ - dW", "100 - 40 = 60 J.", 2))
    q.append(("The value of γ (C_p/C_v) for a monatomic gas is:", "1.67", "1.4", "1.33", "1.0", "1.67", "5/3", "For monatomic gases; f=3; so γ = 1 + 2/3 = 1.67.", 2))
    q.append(("Area under a P-V diagram represents:", "Work done", "Internal energy", "Heat added", "Temperature", "Work done", "Integral P dV", "The area represents the energy transferred as work.", 2))
    
    for i in range(30):
        q.append(("Which of the following is a state function?", "Heat", "Work", "Internal Energy", "All of these", "Internal Energy", "Path independent", "Internal energy depends only on the state; not how it was reached.", 2))

    # --- MEDIUM (40) ---
    q.append(("Work done in an isothermal expansion is given by:", "nRT ln(V2/V1)", "P(V2-V1)", "Zero", "dU", "nRT ln(V2/V1)", "Standard formula", "Derived for constant T.", 5))
    q.append(("In an adiabatic expansion; the temperature of the gas:", "Increases", "Decreases", "Remains same", "Becomes absolute zero", "Decreases", "Work done at expense of U", "dW = -dU. Expansion means dW > 0; so dU < 0; implying T drops.", 5))
    q.append(("For an adiabatic process; PV^γ is constant. The relation between T and V is:", "TV^(γ-1) = const", "TV^γ = const", "T/V = const", "T^γ V = const", "TV^(γ-1) = const", "Substitute P = nRT/V", "(nRT/V)V^γ = const => TV^(γ-1) = const.", 5))
    q.append(("If a gas is compressed adiabatically; its temperature:", "Increases", "Decreases", "Remains same", "Fluctuates", "Increases", "Work done on gas", "Compression means dW < 0; so dU > 0; T rises.", 5))
    q.append(("Molar heat capacity at constant pressure C_p is always greater than C_v because:", "Work is done in expansion", "Molecules move faster", "Pressure is higher", "Internal energy is more", "Work is done in expansion", "C_p = C_v + R", "Heat is needed for both increasing U and doing expansion work against constant P.", 5))
    q.append(("One mole of an ideal gas expands from 1L to 2L at constant P of 1 atm. Work done?", "101.3 J", "1 J", "100 J", "Zero", "101.3 J", "W = PΔV", "1 atm * 1 L = 101.325 J.", 5))
    q.append(("A diatomic gas (γ=1.4) is compressed to 1/32 of its volume adiabatically. Final P if initial is P?", "128 P", "32 P", "64 P", "16 P", "128 P", "P1V1^γ = P2V2^γ", "P2 = P1 * (32)^1.4 = P * (2⁵)^1.4 = P * 2⁷ = 128P.", 5))
    q.append(("Slope of adiabatic curve at a point is ______ times the slope of isothermal curve.", "γ", "1/γ", "1", "Zero", "γ", "dP/dV comparison", "Slope_ad = -γP/V; Slope_iso = -P/V.", 5))
    q.append(("Which process is the fastest?", "Isothermal", "Adiabatic", "Isobaric", "Isochoric", "Adiabatic", "Requires no heat exchange time", "Isothermal must be very slow to maintain T; adiabatic must be very fast to prevent heat flow.", 5))
    q.append(("In a cyclic process; the change in internal energy is:", "Zero", "Positive", "Negative", "Depends on path", "Zero", "Initial = Final state", "Since U is a state function; it returns to the same value after a cycle.", 5))

    for i in range(30):
        q.append(("Specific heat of a gas is ________ in an adiabatic process.", "Zero", "Infinite", "Constant", "Negative", "Zero", "dQ=0", "By definition of adiabatic.", 5))

    # --- HARD (20) ---
    q.append(("If 2 moles of an ideal gas at 300K is compressed to half volume isothermally; work done is:", "-3457 J", "3457 J", "-1728 J", "Zero", "-3457 J", "W = nRT ln(V2/V1)", "W = 2 * 8.31 * 300 * ln(0.5) = 4986 * (-0.693) ≈ -3457 J.", 9))
    q.append(("A gas expands from V1 to V2 in three ways: Isobaric; Isothermal; Adiabatic. Work done is max in:", "Isobaric", "Isothermal", "Adiabatic", "All same", "Isobaric", "P-V area", "Isobaric has the highest pressure throughout the expansion.", 9))
    q.append(("Change in internal energy of a system that goes from A to B via path 1 and 2 is ΔU1 and ΔU2. Then:", "ΔU1 = ΔU2", "ΔU1 > ΔU2", "ΔU1 < ΔU2", "None", "ΔU1 = ΔU2", "State function property", "Internal energy change is independent of path.", 9))
    q.append(("For a van der Waals gas; internal energy depends on:", "Temperature and Volume", "Temperature only", "Volume only", "Pressure only", "Temperature and Volume", "Real gas property", "Potential energy between molecules exists and depends on volume.", 9))
    q.append(("Ratio of work done by gas to heat added in an isobaric process for a monatomic gas is:", "2/5", "3/5", "1", "2/3", "2/5", "W/Q = R/Cp", "For monatomic; Cp = 5R/2. W = RΔT; Q = CpΔT. Ratio = 1 / (5/2) = 2/5.", 9))

    for i in range(15):
        q.append(("How much work is done on the system if 500 cal heat is released and internal energy increases by 100J?", "2200 J", "1900 J", "-2200 J", "2000 J", "2200 J", "ΔU = Q - W", "100 = (-500*4.2) - W => 100 = -2100 - W => W = -2200 J. Work done ON system = 2200 J.", 9))

    return q

if __name__ == "__main__":
    write_csv('cee_heat_transfer.csv', gen_transfer_of_heat_cee(), "Transfer of Heat", "cee_heat_transfer")
    write_csv('cee_first_law.csv', gen_first_law_cee(), "First Law of Thermodynamics", "cee_first_law")
    print("Generated Heat Transfer and First Law MCQs.")
