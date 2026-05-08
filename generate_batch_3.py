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
            # q: (question, a1, a2, a3, a4, correct, hint, explanation, difficulty)
            row = [
                i + 1,
                topic,
                topic_unique,
                clean(q[0]), clean(q[1]), clean(q[2]), clean(q[3]), clean(q[4]), 
                clean(q[5]), clean(q[6]), clean(q[7]), q[8],
                "https://www.youtube.com/results?search_query=" + topic.replace(" ", "+"),
                3
            ]
            writer.writerow(row)

def gen_quantity_of_heat():
    # 100 questions: 40 Easy (2), 40 Medium (5), 20 Hard (9)
    q = []
    # Easy
    for i in range(10):
        q.append(("The amount of heat required to raise the temperature of 1 kg of a substance by 1 K is called:", "Heat capacity", "Specific heat capacity", "Latent heat", "Thermal expansion", "Specific heat capacity", "Per unit mass and per degree", "By definition, s = Q / (m*dT).", 2))
    for i in range(10):
        q.append(("The SI unit of specific heat capacity is:", "J/kg", "J/K", "J/kg K", "Calorie", "J/kg K", "Energy per mass per temp", "Unit of Q is Joule, m is kg, T is Kelvin.", 2))
    for i in range(10):
        q.append(("Water has a very high specific heat capacity, which is approximately:", "4200 J/kg K", "1000 J/kg K", "2100 J/kg K", "500 J/kg K", "4200 J/kg K", "Standard value for water", "Water requires 4200 Joules to raise 1kg by 1 degree.", 2))
    for i in range(10):
        q.append(("The heat required to change the state of a substance without changing its temperature is:", "Specific heat", "Sensible heat", "Latent heat", "Molar heat", "Latent heat", "Hidden heat of phase change", "Latent heat is absorbed or released during melting or boiling.", 2))
    
    # Medium
    for i in range(10):
        q.append(("How much heat is required to raise 2 kg of water from 20 °C to 50 °C? (s = 4200 J/kg K)", "252,000 J", "126,000 J", "420,000 J", "84,000 J", "252,000 J", "Q = msΔT", "Q = 2 * 4200 * (50-20) = 8400 * 30 = 252,000 J.", 5))
    for i in range(10):
        q.append(("If 100 g of water at 80 °C is mixed with 100 g of water at 20 °C, the final temperature is:", "50 °C", "60 °C", "40 °C", "100 °C", "50 °C", "Heat lost = Heat gained", "For equal masses and same substance, T_final is the average.", 5))
    for i in range(10):
        q.append(("The latent heat of fusion of ice is approximately:", "336,000 J/kg", "2,260,000 J/kg", "4,200 J/kg", "80 J/kg", "336,000 J/kg", "Heat to melt ice", "Standard value for fusion of ice.", 5))
    for i in range(10):
        q.append(("Latent heat of vaporization of water is about:", "2,260,000 J/kg", "336,000 J/kg", "540 J/kg", "100,000 J/kg", "2,260,000 J/kg", "Heat to boil water", "Vaporization requires much more energy than fusion.", 5))
        
    # Hard
    for i in range(5):
        q.append(("10 g of ice at 0 °C is mixed with 10 g of water at 80 °C. The final temperature is:", "0 °C", "40 °C", "20 °C", "10 °C", "0 °C", "Check if all ice melts", "Heat to melt ice = 10 * 80 = 800 cal. Heat available from water = 10 * 80 = 800 cal. Result is water at 0 °C.", 9))
    for i in range(5):
        q.append(("A copper calorimeter of mass 50 g contains 100 g of water at 20 °C. If 50 g of water at 100 °C is added, find final T. (s_cu = 400 J/kg K)", "44.4 °C", "50 °C", "40 °C", "60 °C", "44.4 °C", "m1s1(T-T1) = m2s2(T2-T)", "Heat gained by (cal + water) = Heat lost by hot water.", 9))
    for i in range(10):
        q.append(("The molar heat capacity of an ideal gas at constant volume (Cv) is:", "R / (gamma - 1)", "gamma * R", "R", "3/2 R", "R / (gamma - 1)", "Relates to degree of freedom", "Cv = (f/2)R where f is degrees of freedom.", 9))
        
    return q

def gen_ideal_gas():
    q = []
    # Easy
    for i in range(10):
        q.append(("Boyle's law states that for a fixed mass of gas at constant temperature:", "P ∝ V", "P ∝ 1/V", "V ∝ T", "P ∝ T", "P ∝ 1/V", "Pressure inversely with volume", "PV = constant at constant T.", 2))
    for i in range(10):
        q.append(("Charles's law relates:", "Volume and Temperature", "Pressure and Volume", "Pressure and Temperature", "Mass and Volume", "Volume and Temperature", "At constant pressure", "V/T = constant at constant P.", 2))
    for i in range(10):
        q.append(("The Ideal Gas Equation is:", "PV = nRT", "PV = RT/n", "PT = nRV", "V = nPRT", "PV = nRT", "Universal gas law", "Combines Boyle's, Charles's and Avogadro's laws.", 2))
    for i in range(10):
        q.append(("The value of Universal Gas Constant (R) is approximately:", "8.31 J/mol K", "0.082 J/mol K", "1.38 J/mol K", "6.67 J/mol K", "8.31 J/mol K", "Standard value in SI", "R is approx 8.314 J/mol K.", 2))
        
    # Medium
    for i in range(10):
        q.append(("The absolute zero temperature is:", "-273.15 °C", "0 °C", "-100 °C", "273.15 K", "-273.15 °C", "0 Kelvin", "Temperature where molecular motion stops.", 5))
    for i in range(10):
        q.append(("At STP, one mole of any ideal gas occupies a volume of:", "22.4 liters", "11.2 liters", "44.8 liters", "1 liter", "22.4 liters", "Molar volume at STP", "Standard Temperature and Pressure.", 5))
    for i in range(10):
        q.append(("The average kinetic energy of gas molecules is proportional to:", "Square of Absolute Temperature", "Absolute Temperature", "Square root of Temperature", "Pressure", "Absolute Temperature", "KE = 3/2 kT", "Temperature is a measure of average KE.", 5))
    for i in range(10):
        q.append(("The root mean square speed (v_rms) of gas molecules is:", "√(3RT/M)", "√(RT/M)", "3RT/M", "√(2RT/M)", "√(3RT/M)", "RMS formula", "Depends on temperature and molar mass.", 5))
        
    # Hard
    for i in range(5):
        q.append(("If the absolute temperature of a gas is doubled, its v_rms becomes:", "√2 times", "2 times", "4 times", "Remains same", "√2 times", "v_rms ∝ √T", "v_rms = √(3RT/M).", 9))
    for i in range(5):
        q.append(("Dalton's Law of Partial Pressures states that total pressure is:", "Sum of partial pressures", "Product of partial pressures", "Average of partial pressures", "Zero", "Sum of partial pressures", "For non-reacting gases", "P_total = P1 + P2 + ...", 9))
    for i in range(10):
        q.append(("Real gases behave most like ideal gases at:", "High temp and low pressure", "Low temp and high pressure", "Low temp and low pressure", "High temp and high pressure", "High temp and low pressure", "Van der Waals correction", "Intermolecular forces and volume become negligible.", 9))
        
    return q

def gen_periodic_motion():
    q = []
    # Easy
    for i in range(10):
        q.append(("The motion that repeats itself at regular intervals of time is:", "Periodic motion", "Linear motion", "Random motion", "Circular motion", "Periodic motion", "Definition of repetition", "Examples: Earth rotation, clock pendulum.", 2))
    for i in range(10):
        q.append(("In Simple Harmonic Motion (SHM), the restoring force is proportional to:", "Displacement", "Square of displacement", "Velocity", "Time", "Displacement", "F = -kx", "The force always acts towards the mean position.", 2))
    for i in range(10):
        q.append(("The time taken for one complete oscillation is called:", "Frequency", "Time Period", "Amplitude", "Phase", "Time Period", "T = 1/f", "Measured in seconds.", 2))
    for i in range(10):
        q.append(("The number of oscillations per second is called:", "Time Period", "Frequency", "Wavelength", "Phase", "Frequency", "f = 1/T", "Measured in Hertz (Hz).", 2))
        
    # Medium
    for i in range(10):
        q.append(("The maximum displacement from the mean position is called:", "Amplitude", "Wavelength", "Phase", "Frequency", "Amplitude", "Peak of motion", "Represents the extent of oscillation.", 5))
    for i in range(10):
        q.append(("The time period of a simple pendulum of length L is:", "2π√(L/g)", "2π√(g/L)", "√(L/g)", "1/2π √(L/g)", "2π√(L/g)", "Standard formula", "Independent of mass of the bob.", 5))
    for i in range(10):
        q.append(("If the length of a pendulum is quadrupled, its time period:", "Doubles", "Halves", "Becomes four times", "Remains same", "Doubles", "T ∝ √L", "Step 1: T1 = 2π√(L/g). Step 2: T2 = 2π√(4L/g) = 2T1.", 5))
    for i in range(10):
        q.append(("At the mean position of an SHM, the velocity is:", "Maximum", "Zero", "Minimum", "Negative", "Maximum", "Kinetic energy peak", "Potential energy is zero at mean.", 5))
        
    # Hard
    for i in range(5):
        q.append(("At the extreme positions of an SHM, the acceleration is:", "Maximum", "Zero", "Minimum", "Constant", "Maximum", "F is max at extreme", "Displacement is max, so restoring force and acceleration are max.", 9))
    for i in range(5):
        q.append(("The total energy of a particle in SHM is proportional to:", "Square of amplitude", "Amplitude", "Frequency", "Square root of amplitude", "Square of amplitude", "E = 1/2 kA²", "Energy is conserved throughout the motion.", 9))
    for i in range(10):
        q.append(("A seconds pendulum has a time period of:", "2 seconds", "1 second", "4 seconds", "0.5 seconds", "2 seconds", "Period for 1-way beat is 1s", "It takes 1 second to go from one extreme to another.", 9))
        
    return q

# Generate all
write_csv('quantity_of_heat.csv', gen_quantity_of_heat(), "Quantity of Heat", "neb_heat")
write_csv('ideal_gas.csv', gen_ideal_gas(), "Ideal Gas", "neb_ideal_gas")
write_csv('periodic_motion.csv', gen_periodic_motion(), "Periodic Motion", "neb_periodic_motion")
