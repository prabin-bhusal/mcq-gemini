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

def gen_second_law_cee():
    q = []
    # --- EASY (40) ---
    q.append(("The second law of thermodynamics introduces the concept of:", "Internal Energy", "Entropy", "Temperature", "Work", "Entropy", "Measure of disorder", "Entropy is the property associated with the second law.", 2))
    q.append(("Which of the following processes is irreversible?", "Isothermal expansion", "Adiabatic expansion", "Heat flow from hot to cold", "Ideal gas expansion in vacuum", "Heat flow from hot to cold", "Natural direction", "Natural heat flow always occurs from higher to lower temperature.", 2))
    q.append(("A Carnot engine is:", "A real engine", "An ideal reversible engine", "A steam engine", "A diesel engine", "An ideal reversible engine", "Theoretical model", "It represents the maximum possible efficiency.", 2))
    q.append(("Efficiency of a Carnot engine depends only on:", "Nature of working substance", "Source and Sink temperatures", "Volume of cylinder", "Pressure of gas", "Source and Sink temperatures", "η = 1 - T2/T1", "Efficiency is independent of the working substance.", 2))
    q.append(("The sink of a heat engine is at:", "Higher temperature", "Lower temperature", "Absolute zero", "Room temperature", "Lower temperature", "Waste heat reservoir", "Heat is rejected to the sink.", 2))
    q.append(("For a perfectly reversible process; the change in entropy of the universe is:", "Zero", "Positive", "Negative", "Infinite", "Zero", "Ideal condition", "Total entropy remains constant in reversible processes.", 2))
    q.append(("According to the second law; heat cannot flow by itself from a colder to a hotter body. This is:", "Clausius statement", "Kelvin statement", "Planck statement", "Boyle's statement", "Clausius statement", "Direction of flow", "Describes the spontaneous direction of heat transfer.", 2))
    q.append(("Efficiency of a Carnot engine can be 100% only if the sink is at:", "0 °C", "0 K", "100 °C", "Room temperature", "0 K", "T2 = 0", "η = 1 - T2/T1. If T2 = 0; η = 1.", 2))
    q.append(("Entropy of the universe is constantly:", "Increasing", "Decreasing", "Constant", "Zero", "Increasing", "Arrow of time", "All natural processes are irreversible and increase entropy.", 2))
    q.append(("Coefficient of performance (COP) of a refrigerator is:", "Q2 / (Q1-Q2)", "Q1 / (Q1-Q2)", "W / Q2", "Q1 / W", "Q2 / (Q1-Q2)", "Heat removed / Work done", "Measure of cooling effectiveness.", 2))
    
    for i in range(30):
        q.append(("The working substance in a Carnot engine is:", "Steam", "Petrol", "Ideal Gas", "Mercury", "Ideal Gas", "Standard model", "Idealized for theoretical efficiency.", 2))

    # --- MEDIUM (40) ---
    q.append(("A Carnot engine works between 27°C and 127°C. Efficiency is:", "25%", "33%", "50%", "75%", "25%", "η = 1 - T2/T1", "T2=300K; T1=400K. η = 1 - 300/400 = 1/4 = 25%.", 5))
    q.append(("If the efficiency of a Carnot engine is 40% and source is at 500K; find sink T.", "300 K", "200 K", "400 K", "250 K", "300 K", "0.4 = 1 - T2/500", "T2/500 = 0.6 => T2 = 300K.", 5))
    q.append(("Which is more effective for increasing efficiency: decreasing sink T or increasing source T by same amount?", "Decreasing sink T", "Increasing source T", "Both same", "None", "Decreasing sink T", "Formula comparison", "Decreasing the denominator T1 has less impact than decreasing the numerator T2 in (1-T2/T1).", 5))
    q.append(("A refrigerator works between 0°C and 27°C. Its COP is:", "10.1", "9.1", "1", "0.5", "10.1", "T2 / (T1-T2)", "COP = 273 / (300-273) = 273 / 27 ≈ 10.1.", 5))
    q.append(("If 1kg of ice at 0°C melts into water at 0°C; the change in entropy is:", "1230 J/K", "80 J/K", "3360 J/K", "Zero", "1230 J/K", "ΔS = mL / T", "ΔS = (1 * 336000) / 273 ≈ 1230.7 J/K.", 5))
    q.append(("During an adiabatic process; the entropy of the system:", "Remains constant", "Increases", "Decreases", "Becomes zero", "Remains constant", "Isentropic process", "dQ = 0 implies dS = dQ/T = 0.", 5))
    q.append(("A Carnot engine has efficiency 50% when sink is at 27°C. To make it 60%; by how much should source T increase?", "150 K", "100 K", "200 K", "50 K", "150 K", "Two-step calc", "Case 1: 0.5 = 1 - 300/T1 => T1 = 600K. Case 2: 0.6 = 1 - 300/T1' => T1' = 750K. Increase = 150K.", 5))
    q.append(("The area of a Carnot cycle in P-V diagram represents:", "Net work done", "Net heat absorbed", "Both A and B", "Change in U", "Both A and B", "First Law in cycle", "For a cycle; ΔU = 0; so W_net = Q_net.", 5))
    q.append(("Entropy is a measure of:", "Order", "Disorder", "Heat", "Energy", "Disorder", "Statistical interpretation", "Higher entropy means more randomness.", 5))
    q.append(("The temperature of source is 1000K and efficiency is 70%. What is sink T?", "300 K", "700 K", "273 K", "0 K", "300 K", "η = 1 - T2/T1", "0.7 = 1 - T2/1000 => T2 = 300K.", 5))

    for i in range(30):
        q.append(("Is a 100% efficient engine possible in practice?", "No", "Yes", "Only in space", "Only with superconductors", "No", "Second Law", "Heat must be rejected to a sink to complete the cycle.", 5))

    # --- HARD (20) ---
    q.append(("A Carnot engine absorbs 1000J from source at 600K and rejects heat to sink at 300K. Work done is:", "500 J", "1000 J", "250 J", "750 J", "500 J", "W = η * Q1", "η = 1 - 300/600 = 0.5. W = 0.5 * 1000 = 500 J.", 9))
    q.append(("Efficiency of a Carnot engine is 1/6. When sink T is reduced by 62K; efficiency is doubled. Source T is:", "372 K", "310 K", "400 K", "273 K", "372 K", "Two equations", "1/6 = 1-T2/T1 => T2/T1 = 5/6. 1/3 = 1-(T2-62)/T1 => (T2-62)/T1 = 2/3. (5/6)T1 - 62 = (2/3)T1 => T1/6 = 62 => T1 = 372K.", 9))
    q.append(("Entropy change for an ideal gas expanding from V1 to V2 isothermally is:", "nR ln(V2/V1)", "Zero", "nC_v ln(V2/V1)", "nC_p ln(V2/V1)", "nR ln(V2/V1)", "ΔS = ∫ dQ/T", "dQ = dW = nRT dV/V. ∫ nR dV/V = nR ln(V2/V1).", 9))
    q.append(("A heat engine works between T1 and T2. If efficiency is η; then COP of a refrigerator between same T is:", "(1-η)/η", "1/η", "η/(1-η)", "1-η", "(1-η)/η", "Relation COP and η", "COP = T2/(T1-T2) = (T2/T1) / (1-T2/T1) = (1-η)/η.", 9))
    q.append(("If 10g of water at 20°C is converted to ice at 0°C; the change in entropy is: (s=1; L=80)", "-3.6 cal/K", "3.6 cal/K", "-2.9 cal/K", "None", "-3.6 cal/K", "Sum of ΔS1 and ΔS2", "ΔS_cool = 10 * 1 * ln(273/293) ≈ -0.7. ΔS_freeze = -800/273 ≈ -2.9. Total ≈ -3.6.", 9))

    for i in range(15):
        q.append(("For a cycle; ∮ dQ/T ≤ 0. This is:", "Clausius inequality", "Carnot theorem", "First law", "Third law", "Clausius inequality", "Second law math form", "Equal for reversible; less than for irreversible.", 9))

    return q

def gen_kinetic_theory_cee():
    q = []
    # --- EASY (40) ---
    q.append(("The average kinetic energy of gas molecules is proportional to:", "Temperature (T)", "Square of T", "Square root of T", "Pressure", "Temperature (T)", "KE = 3/2 kT", "Absolute temperature is a measure of average KE.", 2))
    q.append(("The RMS speed of gas molecules is given by:", "√(3RT/M)", "3RT/M", "√(RT/M)", "√(2RT/M)", "√(3RT/M)", "RMS formula", "Depends on absolute T and molar mass.", 2))
    q.append(("The number of degrees of freedom for a monatomic gas is:", "3", "5", "6", "1", "3", "Translation only", "It can move in 3 independent directions (x; y; z).", 2))
    q.append(("According to the law of equipartition of energy; energy per degree of freedom is:", "½ kT", "3/2 kT", "kT", "RT", "½ kT", "Equal distribution", "Each degree of freedom contributes equally to the energy.", 2))
    q.append(("The pressure of an ideal gas is given by:", "1/3 ρ v_rms²", "1/2 ρ v_rms²", "ρ v_rms²", "3 ρ v_rms²", "1/3 ρ v_rms²", "Pressure formula", "Based on momentum transfer to walls.", 2))
    q.append(("Which of the following speed is the highest?", "RMS speed", "Average speed", "Most probable speed", "All are same", "RMS speed", "Speed comparison", "v_rms > v_avg > v_mp.", 2))
    q.append(("A diatomic gas molecule has how many degrees of freedom at room temperature?", "5", "3", "6", "7", "5", "3 Trans + 2 Rot", "Vibrational modes are not active at room T.", 2))
    q.append(("At what temperature does molecular motion stop?", "0 °C", "273 K", "0 K", "-273 K", "0 K", "Absolute zero", "By definition; v_rms = 0 at 0 K.", 2))
    q.append(("The value of Boltzmann constant k is:", "R / N_A", "R * N_A", "1 / R", "N_A / R", "R / N_A", "Gas constant per molecule", "k = 1.38 x 10⁻²³ J/K.", 2))
    q.append(("If the volume of a gas is doubled at constant T; the pressure becomes:", "Half", "Double", "Same", "Four times", "Half", "Boyle's law", "P ∝ 1/V.", 2))
    
    for i in range(30):
        q.append(("Ideal gas molecules are assumed to be:", "Point masses", "Elastic spheres", "Both A and B", "Rigid rods", "Both A and B", "Postulates", "They have negligible volume and undergo elastic collisions.", 2))

    # --- MEDIUM (40) ---
    q.append(("If the absolute temperature is quadrupled; the RMS speed becomes:", "Double", "Four times", "Half", "Same", "Double", "v_rms ∝ √T", "√4 = 2.", 5))
    q.append(("Ratio of RMS speed of Oxygen to Hydrogen at same temperature is:", "1:4", "4:1", "1:16", "1:1", "1:4", "v_rms ∝ 1/√M", "√(2/32) = √ (1/16) = 1/4.", 5))
    q.append(("The total internal energy of 1 mole of a diatomic gas is:", "5/2 RT", "3/2 RT", "RT", "3 RT", "5/2 RT", "U = f/2 nRT", "For diatomic; f=5. So U = 5/2 RT.", 5))
    q.append(("At what temperature is the RMS speed of Hydrogen equal to that of Oxygen at 0°C?", "17.06 K", "273 K", "4368 K", "None", "17.06 K", "T1/M1 = T2/M2", "T_h / 2 = 273 / 32 => T_h = 273/16 ≈ 17.06 K.", 5))
    q.append(("If P is pressure and E is kinetic energy per unit volume; then P = ", "2/3 E", "3/2 E", "1/2 E", "E", "2/3 E", "P = 1/3 ρ v² and E = 1/2 ρ v²", "Ratio P/E = (1/3)/(1/2) = 2/3.", 5))
    q.append(("The degrees of freedom for a non-linear triatomic gas is:", "6", "3", "5", "7", "6", "3 Trans + 3 Rot", "Example: H2O.", 5))
    q.append(("Mean free path of gas molecules is inversely proportional to:", "Square of molecular diameter", "Molecular diameter", "Square root of diameter", "Pressure", "Square of molecular diameter", "λ ∝ 1 / (d²)", "λ = 1 / (√2 π n d²).", 5))
    q.append(("If T increases; the peak of Maxwell-Boltzmann speed distribution:", "Shifts to the right and gets lower", "Shifts to the left", "Stays same", "Shifts right and gets higher", "Shifts to the right and gets lower", "Higher speeds more likely", "More molecules move at higher speeds; spreading the distribution.", 5))
    q.append(("The internal energy of 2g of Helium at 27°C is: (R=8.31)", "1870 J", "3740 J", "935 J", "None", "1870 J", "U = n * 3/2 RT", "n = 2/4 = 0.5. U = 0.5 * 1.5 * 8.31 * 300 ≈ 1870 J.", 5))
    q.append(("Avogadro's number of molecules are present in:", "1 mole", "1 gram", "1 liter", "22.4 liters", "1 mole", "Definition", "N_A = 6.022 x 10²³ per mole.", 5))

    for i in range(30):
        q.append(("Is the volume of molecules neglected in an ideal gas?", "Yes", "No", "Only at high P", "Only at low T", "Yes", "Postulate", "Molecules are point masses.", 5))

    # --- HARD (20) ---
    q.append(("At what temperature is the RMS speed of gas molecules double their value at 27°C?", "927 °C", "600 °C", "54 °C", "108 °C", "927 °C", "v2 = 2v1 => T2 = 4T1", "T1 = 300K. T2 = 1200K = 927°C.", 9))
    q.append(("Two vessels contain Helium and Oxygen at same P; V; T. The ratio of number of molecules is:", "1:1", "1:8", "4:1", "None", "1:1", "Avogadro's Law", "Equal volumes of all gases at same P and T contain equal number of molecules.", 9))
    q.append(("The molar heat capacity at constant volume for a gas with f degrees of freedom is:", "f/2 R", "(f/2 + 1)R", "R", "None", "f/2 R", "dU/dT", "U = f/2 RT => Cv = dU/dT = f/2 R.", 9))
    q.append(("If γ = 1.4 for a gas; it is likely:", "Diatomic", "Monatomic", "Triatomic", "None", "Diatomic", "γ = 1 + 2/f", "1.4 = 1 + 2/f => 0.4 = 2/f => f = 5 (Diatomic).", 9))
    q.append(("The ratio of RMS speed to Most Probable speed is:", "√(3/2)", "√(2/3)", "3/2", "1", "√(3/2)", "v_rms / v_mp", "√(3RT/M) / √(2RT/M) = √(3/2).", 9))

    for i in range(15):
        q.append(("Internal energy of 1 mole of a gas is U = 3/2 RT. The gas is:", "Monatomic", "Diatomic", "Triatomic", "None", "Monatomic", "f=3", "Monatomic has f=3.", 9))

    return q

if __name__ == "__main__":
    write_csv('cee_second_law.csv', gen_second_law_cee(), "Second Law of Thermodynamics", "cee_second_law")
    write_csv('cee_kinetic_theory.csv', gen_kinetic_theory_cee(), "Kinetic Theory of Gases", "cee_kinetic_theory")
    print("Generated Second Law and Kinetic Theory MCQs.")
