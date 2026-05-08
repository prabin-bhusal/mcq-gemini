import csv
import random

def clean(text):
    if not isinstance(text, str):
        return text
    # Replace symbols for better formatting
    text = text.replace("m/s^2", "ms⁻²")
    text = text.replace("m/s", "ms⁻¹")
    text = text.replace("^2", "²")
    text = text.replace("^3", "³")
    text = text.replace("10^-", "10⁻")
    text = text.replace(",", ";")
    return text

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

def gen_physical_quantities():
    questions = []
    
    # Easy (Level 2): 40 questions
    easy = [
        ("Which of the following is a fundamental physical quantity?", "Velocity", "Force", "Mass", "Pressure", "Mass", "Self-defined and independent", "Step 1: Fundamental quantities are not derived from others. Step 2: Mass is one of the 7 base quantities.", 2),
        ("The SI unit of luminous intensity is:", "Lumen", "Candela", "Lux", "Watt", "Candela", "Basic SI unit", "Step 1: Luminous intensity is a fundamental quantity. Step 2: Its SI unit is candela (cd).", 2),
        ("How many fundamental quantities are there in the SI system?", "5", "7", "9", "3", "7", "Base quantities", "Step 1: The SI system defines 7 base units: m; kg; s; A; K; mol; cd.", 2),
        ("Which of the following is a supplementary quantity in SI?", "Temperature", "Current", "Plane angle", "Mass", "Plane angle", "Sub-fundamental", "Step 1: SI has two supplementary units: radian (plane angle) and steradian (solid angle).", 2),
        ("The SI unit of amount of substance is:", "Gram", "Kilogram", "Mole", "Number", "Mole", "Quantity of matter", "Step 1: Mole is the unit for amount of substance.", 2),
        ("Which system of units is also known as the British system?", "MKS", "CGS", "FPS", "SI", "FPS", "Foot-Pound-Second", "Step 1: FPS was developed in Britain.", 2),
        ("What is the SI unit of temperature?", "Celsius", "Fahrenheit", "Kelvin", "Rankine", "Kelvin", "Absolute scale", "Step 1: Kelvin is the base unit for thermodynamic temperature.", 2),
        ("The value of 1 nanometre (nm) is:", "10⁻⁶ m", "10⁻⁹ m", "10⁻¹² m", "10⁻³ m", "10⁻⁹ m", "Prefix nano", "Step 1: Nano prefix represents 10⁻⁹.", 2),
        ("Accuracy in measurement refers to:", "Consistency of results", "Closeness to true value", "Number of digits", "Instrument error", "Closeness to true value", "True value proximity", "Step 1: Accuracy is how near the measured value is to the actual value.", 2),
        ("Precision in measurement refers to:", "Closeness to true value", "Consistency of repeated measurements", "Smallest unit", "Zero error", "Consistency of repeated measurements", "Consistency", "Step 1: Precision is the degree of agreement between multiple measurements.", 2),
        ("The unit of solid angle is:", "Radian", "Steradian", "Degree", "Grade", "Steradian", "3D angle", "Step 1: Steradian (sr) is the supplementary unit for solid angle.", 2),
        ("Which of the following is a derived quantity?", "Length", "Time", "Density", "Temperature", "Density", "Mass per unit volume", "Step 1: Density = Mass / Volume; so it is derived from mass and length.", 2),
        ("The study of physics deals with the interaction between:", "Life and Death", "Matter and Energy", "Chemicals", "Societies", "Matter and Energy", "Basic definition", "Step 1: Physics is the science of matter; energy; and their interactions.", 2),
        ("In Physical Quantity = nu; what does 'u' represent?", "Number", "Unit", "Unknown", "Universal constant", "Unit", "Standard of reference", "Step 1: Any measurement is expressed as a number (n) times its unit (u).", 2),
        ("The CGS system stands for:", "Centimetre-Gram-Second", "Cold-Gas-Solid", "Current-Gravity-Speed", "None", "Centimetre-Gram-Second", "French system", "Step 1: Length in cm; mass in g; time in s.", 2),
        ("Who introduced the concept of physical dimension in 1822?", "Newton", "Maxwell", "Joseph Fourier", "Lord Kelvin", "Joseph Fourier", "Historical fact", "Step 1: Fourier introduced dimensional analysis in 1822.", 2),
        ("The prefix 'Giga' (G) represents:", "10⁶", "10⁹", "10¹²", "10³", "10⁹", "Metric prefix", "Step 1: Giga is 10⁹.", 2),
        ("The number of significant figures in 21.48 is:", "2", "3", "4", "5", "4", "All non-zeros significant", "Step 1: All non-zero digits are significant.", 2),
        ("Leading zeros (zeros at the beginning) are:", "Always significant", "Never significant", "Significant if after decimal", "Depends on mass", "Never significant", "Sig-fig rules", "Step 1: Zeros at the start of a number are just placeholders.", 2),
        ("The unit named after a scientist should be written with a symbol starting with:", "Small letter", "Capital letter", "Italics", "Greek letter", "Capital letter", "Convention", "Step 1: Symbols for units named after people (like N for Newton) are capitalized.", 2),
        ("Which of the following has no unit?", "Plane angle", "Solid angle", "Relative density", "Pressure", "Relative density", "Ratio of same quantities", "Step 1: RD = Density of substance / Density of water (units cancel).", 2),
        ("1 metre is equal to approximately how many feet?", "2.2", "3.2", "1.5", "5.0", "3.2", "Conversion factor", "Step 1: 1m ≈ 3.28 ft; approx 3.2 mentioned in text.", 2),
        ("The time taken by light to travel in vacuum during 1/299 792 458 s is:", "1 second", "1 metre", "1 minute", "1 light year", "1 metre", "Definition of metre", "Step 1: This is the modern definition of a metre.", 2),
        ("The SI unit of electric current is:", "Volt", "Ohm", "Ampere", "Watt", "Ampere", "Base unit", "Step 1: Ampere (A) is the fundamental unit for current.", 2),
        ("Which of the following is NOT a fundamental quantity?", "Time", "Temperature", "Weight", "Length", "Weight", "Force type", "Step 1: Weight is a force (mass x gravity); so it is derived.", 2),
        ("The word 'Physics' is derived from which Greek word?", "Phusis", "Logos", "Bios", "Chem", "Phusis", "Origin", "Step 1: Phusis means origin or nature.", 2),
        ("Significant figures represent:", "Total digits", "Certain digits + one uncertain digit", "Only certain digits", "Only decimal places", "Certain digits + one uncertain digit", "Measurement precision", "Step 1: The last digit in a measurement is always estimated.", 2),
        ("How many significant figures are in 0.0015?", "4", "2", "3", "5", "2", "Ignore leading zeros", "Step 1: Leading zeros are not significant. Only '1' and '5' count.", 2),
        ("Which instrument is likely to have more significant figures for length?", "Metre scale", "Vernier callipers", "Screw gauge", "Wooden ruler", "Screw gauge", "Highest precision", "Step 1: Screw gauge measures more precisely (e.g. 3 decimal places in cm).", 2),
        ("Dimensional formula for Mass is represented by:", "M", "L", "T", "K", "M", "Dimension symbol", "Step 1: [M] for mass; [L] for length; [T] for time.", 2),
        ("Parallax method is used to measure:", "Small mass", "Short time", "Large distances (like stars)", "Density", "Large distances (like stars)", "Indirect measurement", "Step 1: Used for astronomical distances.", 2),
        ("1 AU (Astronomical Unit) is the distance between:", "Earth and Moon", "Earth and Sun", "Sun and Mars", "Galaxy edges", "Earth and Sun", "Space scale", "Step 1: Average distance from Earth to Sun.", 2),
        ("The unit of frequency is:", "Second", "Hertz", "Metre", "Pascal", "Hertz", "Cycles per second", "Step 1: Hertz (Hz) is 1/s.", 2),
        ("Which of the following is a dimensionless quantity?", "Angle", "Force", "Work", "Energy", "Angle", "Arc / Radius", "Step 1: Angle = Length/Length; so it has no dimensions.", 2),
        ("What is the dimension of time?", "[T]", "[M]", "[L]", "[A]", "[T]", "Standard symbol", "Step 1: Time is one of the base dimensions.", 2),
        ("The prefix 'Micro' (μ) represents:", "10⁻³", "10⁻⁶", "10⁻⁹", "10⁻¹²", "10⁻⁶", "Metric prefix", "Step 1: Micro is one millionth.", 2),
        ("Which of the following is a vector quantity mentioned as derived?", "Speed", "Pressure", "Force", "Temperature", "Force", "Derived and Vector", "Step 1: Force = mass x acceleration. It has direction.", 2),
        ("Error that occurs due to faulty calibration of instrument is:", "Random error", "Systematic error", "Personal error", "Parallax error", "Systematic error", "Predictable error", "Step 1: Systematic errors are consistent and due to equipment or method.", 2),
        ("To minimize random errors; one should:", "Change the instrument", "Take mean of several observations", "Calibrate the scale", "Use only one reading", "Take mean of several observations", "Statistical approach", "Step 1: Averaging cancels out random fluctuations.", 2),
        ("The SI unit of force is:", "Kilogram", "Newton", "Pascal", "Joule", "Newton", "Named after scientist", "Step 1: 1 N = 1 kg ms⁻².", 2),
    ]

    # Medium (Level 5): 40 questions
    medium = [
        ("The dimensional formula for Force is:", "MLT⁻²", "ML²T⁻²", "MLT⁻¹", "ML⁻¹T⁻²", "MLT⁻²", "F = ma", "Step 1: Mass [M]; Accel [LT⁻²]. Step 2: F = [M][LT⁻²] = [MLT⁻²].", 5),
        ("If x = at + bt²; where x is distance and t is time; the dimension of 'b' is:", "LT⁻¹", "LT⁻²", "L", "T⁻²", "LT⁻²", "Principle of Homogeneity", "Step 1: [bt²] must be [L]. Step 2: [b] = [L]/[T²] = [LT⁻²].", 5),
        ("How many significant figures are in 200.00?", "1", "3", "5", "2", "5", "Trailing zeros after decimal", "Step 1: Trailing zeros in a decimal number are significant.", 5),
        ("The pressure P = F/A. Its dimensional formula is:", "ML⁻¹T⁻²", "MLT⁻²", "ML²T⁻²", "M⁻¹L³T⁻²", "ML⁻¹T⁻²", "Force / Area", "Step 1: Force [MLT⁻²]; Area [L²]. Step 2: P = [MLT⁻²]/[L²] = [ML⁻¹T⁻²].", 5),
        ("The dimension of Universal Gravitational Constant (G) is:", "M⁻¹L³T⁻²", "ML³T⁻²", "MLT⁻²", "L³T⁻²", "M⁻¹L³T⁻²", "F = G m1m2 / r²", "Step 1: G = Fr²/m². Step 2: [MLT⁻²][L²] / [M²] = [M⁻¹L³T⁻²].", 5),
        ("If L = 2.34 cm and W = 1.2 cm; the area L*W should be expressed as:", "2.808 cm²", "2.81 cm²", "2.8 cm²", "3 cm²", "2.8 cm²", "Multiplication rule", "Step 1: Result must have same sig-figs as the least precise factor (1.2 has 2 sig-figs).", 5),
        ("Which of the following pairs have the same dimensions?", "Force and Power", "Work and Torque", "Pressure and Force", "Mass and Weight", "Work and Torque", "Energy nature", "Step 1: Both have dimension [ML²T⁻²].", 5),
        ("The number of significant figures in 0.007 is:", "1", "4", "3", "2", "1", "Leading zeros", "Step 1: Only '7' is significant.", 5),
        ("The dimension of Power is:", "ML²T⁻³", "ML²T⁻²", "MLT⁻³", "MLT⁻²", "ML²T⁻³", "Work / Time", "Step 1: Work [ML²T⁻²]; Time [T]. Step 2: [ML²T⁻²]/[T] = [ML²T⁻³].", 5),
        ("A physical quantity X is given by X = A²B / C. The % error in X is:", "2ΔA/A + ΔB/B + ΔC/C", "ΔA/A + ΔB/B + ΔC/C", "2ΔA/A + ΔB/B - ΔC/C", "ΔA + ΔB + ΔC", "2ΔA/A + ΔB/B + ΔC/C", "Error propagation", "Step 1: Errors in products and quotients always add up.", 5),
        ("The dimension of Surface Tension (T = F/L) is:", "MT⁻²", "MLT⁻²", "ML⁻¹T⁻²", "M", "MT⁻²", "Force / Length", "Step 1: [MLT⁻²] / [L] = [MT⁻²].", 5),
        ("1 light year is equal to:", "9.46 x 10¹⁵ m", "3 x 10⁸ m", "1.5 x 10¹¹ m", "10¹² m", "9.46 x 10¹⁵ m", "Distance in one year", "Step 1: Speed x Time = (3x10⁸) x (365x24x3600).", 5),
        ("Which of the following is NOT possible for a physical quantity?", "Units but no dimensions", "Dimensions but no units", "Neither units nor dimensions", "Both units and dimensions", "Dimensions but no units", "Logical constraint", "Step 1: If it has dimensions; it must have a unit.", 5),
        ("Dimension of Planck's Constant (h = E/f) is:", "ML²T⁻¹", "ML²T⁻²", "MLT⁻¹", "MLT⁻²", "ML²T⁻¹", "Energy / Frequency", "Step 1: Energy [ML²T⁻²]; Frequency [T⁻¹]. Step 2: [ML²T⁻²]/[T⁻¹] = [ML²T⁻¹].", 5),
        ("If the error in measurement of radius of a sphere is 2%; the error in volume is:", "2%", "4%", "6%", "8%", "6%", "V ∝ R³", "Step 1: ΔV/V = 3 ΔR/R = 3 * 2% = 6%.", 5),
        ("Specific heat capacity (s = Q / mΔT) has dimensions:", "L²T⁻²K⁻¹", "ML²T⁻²K⁻¹", "L²T⁻²", "M⁻¹L²T⁻²", "L²T⁻²K⁻¹", "Energy / (Mass * Temp)", "Step 1: [ML²T⁻²] / [M][K] = [L²T⁻²K⁻¹].", 5),
        ("The density of mercury is 13.6 g/cm³. In SI units it is:", "136 kg/m³", "13600 kg/m³", "1.36 kg/m³", "13.6 kg/m³", "13600 kg/m³", "Multiply by 1000", "Step 1: 1 g/cm³ = 1000 kg/m³.", 5),
        ("Which of the following quantities has the dimension [ML⁻¹T⁻¹]?", "Viscosity", "Surface Tension", "Pressure", "Work", "Viscosity", "F = 6πηrv", "Step 1: η = F / (rv). [MLT⁻²] / [L][LT⁻¹] = [ML⁻¹T⁻¹].", 5),
        ("The least count of a standard metre scale is:", "1 cm", "1 mm", "0.1 mm", "0.01 mm", "1 mm", "Smallest division", "Step 1: Usually 1mm or 0.1cm.", 5),
        ("Parsec is a unit of:", "Time", "Distance", "Frequency", "Angle", "Distance", "Parallactic Second", "Step 1: Used in astronomy; 1 parsec ≈ 3.26 light years.", 5),
        ("If velocity v; force F and time T are taken as fundamental; then mass has dimension:", "FTV⁻¹", "FTV", "F⁻¹TV", "FT⁻¹V", "FTV⁻¹", "F = ma = m v/t", "Step 1: m = Ft/v = [F][T][V⁻¹].", 5),
        ("Dimension of Angular Momentum is same as:", "Work", "Torque", "Planck's Constant", "Force", "Planck's Constant", "L = mvr", "Step 1: [M][LT⁻¹][L] = [ML²T⁻¹]. Same as h.", 5),
        ("How many significant figures are in 1.00 x 10³?", "1", "2", "3", "4", "3", "Scientific notation", "Step 1: All digits in the coefficient of scientific notation are significant.", 5),
        ("The percentage error in measurement of mass and speed are 2% and 3%. Max error in K.E. is:", "5%", "11%", "8%", "1%", "8%", "KE = 1/2 mv²", "Step 1: %E = %m + 2*%v = 2 + 2*3 = 8%.", 5),
        ("Dimension of Stress is same as:", "Force", "Pressure", "Strain", "Work", "Pressure", "Force / Area", "Step 1: Both are F/A.", 5),
        ("Strain is a _______ quantity.", "Fundamental", "Dimensionless", "Vector", "Scalar with dimensions", "Dimensionless", "Ratio of lengths", "Step 1: ΔL / L has no dimensions.", 5),
        ("1 degree is equal to how many radians?", "π/180", "180/π", "π", "2π", "π/180", "Conversion", "Step 1: 180° = π rad.", 5),
        ("Coefficient of friction is:", "Unitless and dimensionless", "Has unit Newton", "Has dimensions of force", "None", "Unitless and dimensionless", "Ratio of forces", "Step 1: f / N is ratio of two forces.", 5),
        ("The value of 1 calorie is approximately:", "4.2 J", "1 J", "1000 J", "0.24 J", "4.2 J", "Heat to energy", "Step 1: 1 cal ≈ 4.184 J.", 5),
        ("Dimensional formula for Frequency is:", "T⁻¹", "T", "LT⁻¹", "M⁰L⁰T⁻¹", "T⁻¹", "1 / Time", "Step 1: Frequency is cycles per second.", 5),
        ("Relative error is defined as:", "Mean absolute error / Mean value", "Absolute error + Mean value", "Mean value / Absolute error", "None", "Mean absolute error / Mean value", "Definition", "Step 1: It shows the ratio of error to the value.", 5),
        ("Which constant has no dimensions?", "Gravitational constant", "Planck's constant", "Relative permeability", "Gas constant", "Relative permeability", "Ratio of same properties", "Step 1: μ/μ₀ is a ratio.", 5),
        ("Dimension of [ML²T⁻²] corresponds to:", "Force", "Work", "Power", "Pressure", "Work", "Energy dimension", "Step 1: Work = Force x Distance = [MLT⁻²][L].", 5),
        ("Number of significant figures in 5.300 is:", "2", "3", "4", "1", "4", "Trailing zeros", "Step 1: Zeros at the end after decimal are significant.", 5),
        ("Round off 2.345 to three significant figures:", "2.34", "2.35", "2.30", "2.40", "2.34", "Odd-even rule", "Step 1: Since 4 is even; we keep it as is (Nepal convention often uses round to even).", 5),
        ("Dimensions of impulse are same as:", "Force", "Momentum", "Work", "Power", "Momentum", "F x t = Δp", "Step 1: Both have [MLT⁻¹].", 5),
        ("1 MeV is equal to:", "1.6 x 10⁻¹³ J", "1.6 x 10⁻¹⁹ J", "10⁶ J", "1 J", "1.6 x 10⁻¹³ J", "Million electron Volts", "Step 1: 10⁶ x 1.6x10⁻¹⁹ = 1.6x10⁻¹³.", 5),
        ("Which of the following is a physical quantity?", "Happiness", "Mass", "Beauty", "Kindness", "Mass", "Measurable", "Step 1: Only mass can be measured numerically.", 5),
        ("Dimensional analysis can be used to:", "Check correctness of equation", "Derive relation between quantities", "Convert units", "All of above", "All of above", "Applications", "Step 1: These are the three main uses of dimensions.", 5),
        ("The dimension of Angle is:", "M⁰L⁰T⁰", "L", "L⁻¹", "M", "M⁰L⁰T⁰", "Dimensionless", "Step 1: Angle is a ratio of lengths.", 5),
    ]

    # Hard (Level 9): 20 questions
    hard = [
        ("The dimension of the ratio of Angular Momentum to Linear Momentum is:", "L", "M", "T", "ML", "L", "mvr / mv", "Step 1: (mvr) / (mv) = r. Dimension is [L].", 9),
        ("If Force (F); Velocity (V) and Time (T) are basic units; dimension of Energy is:", "FVT", "FV²T", "FVT²", "F⁻¹VT", "FVT", "Work = F x d = F x (v*t)", "Step 1: [E] = [F][L] = [F][VT] = [FVT].", 9),
        ("The Vander Waals equation is (P + a/V²)(V - b) = RT. The dimension of 'a' is:", "ML⁵T⁻²", "ML³T⁻²", "L⁶", "ML⁻¹T⁻²", "ML⁵T⁻²", "Pressure + a/V²", "Step 1: [a/V²] = [P] => [a] = [P][V²] = [ML⁻¹T⁻²][L⁶] = [ML⁵T⁻²].", 9),
        ("The dimension of 1/√(μ₀ε₀) is same as:", "Velocity", "Acceleration", "Force", "Energy", "Velocity", "Speed of light", "Step 1: c = 1/√(μ₀ε₀).", 9),
        ("If energy E; velocity v and time t are fundamental; dimension of surface tension is:", "Ev⁻²t⁻²", "Ev⁻¹t⁻²", "E²v⁻¹t", "Evt⁻²", "Ev⁻²t⁻²", "T = F/L = (E/L)/L = E/L²", "Step 1: L = vt. Step 2: T = E / (vt)² = Ev⁻²t⁻².", 9),
        ("Which of the following is NOT a limitation of dimensional analysis?", "It doesn't give value of constants", "It fails for sums of terms", "It cannot derive trig relations", "It cannot check unit consistency", "It cannot check unit consistency", "Capability", "Step 1: It *can* check consistency. Others are limitations.", 9),
        ("The dimension of Thermal Conductivity (K) is:", "MLT⁻³K⁻¹", "ML²T⁻³K⁻¹", "MLT⁻²K⁻¹", "ML²T⁻²K⁻¹", "MLT⁻³K⁻¹", "Q/t = KAΔT/L", "Step 1: K = (Q*L) / (t*A*ΔT) = [ML²T⁻²][L] / [T][L²][K] = [MLT⁻³K⁻¹].", 9),
        ("In the relation y = A sin(ωt - kx); the dimension of k is:", "L⁻¹", "T⁻¹", "L", "LT⁻¹", "L⁻¹", "kx must be dimensionless", "Step 1: [kx] = 1 => [k] = 1/[x] = [L⁻¹].", 9),
        ("A calorie is a unit of heat and equals 4.2 J. If we use new units where mass is α kg; length β m and time γ s; 1 cal is:", "4.2 α⁻¹β⁻²γ²", "4.2 αβ²γ⁻²", "4.2 α⁻²β⁻¹γ", "None", "4.2 α⁻¹β⁻²γ²", "n2 = n1 [M1/M2][L1/L2]²[T1/T2]⁻²", "Step 1: n2 = 4.2 [1/α][1/β]²[1/γ]⁻² = 4.2 α⁻¹β⁻²γ².", 9),
        ("The dimension of Coefficient of Viscosity is:", "ML⁻¹T⁻¹", "MLT⁻¹", "ML⁻¹T⁻²", "M⁻¹L⁻¹T", "ML⁻¹T⁻¹", "Stoke's Law", "Step 1: η = F / (6πrv) = [MLT⁻²] / ([L][LT⁻¹]) = [ML⁻¹T⁻¹].", 9),
        ("If Planck's constant h and Speed of light c are fundamental; which of these has dimension of length?", "√(h/c)", "h/c", "hc", "None", "None", "Need more variables", "Step 1: h [ML²T⁻¹]; c [LT⁻¹]. No combination of just h and c gives L without M.", 9),
        ("The dimension of Electric Permittivity (ε₀) is:", "M⁻¹L⁻³T⁴A²", "ML³T⁻⁴A⁻²", "MLT⁻²", "M⁻¹L³T⁻²", "M⁻¹L⁻³T⁴A²", "Coulomb's Law", "Step 1: ε₀ = q² / (4πFr²) = [AT]² / ([MLT⁻²][L²]) = [M⁻¹L⁻³T⁴A²].", 9),
        ("The time period T of a bubble depends on P; d and E. Then T ∝:", "P⁻⁵/⁶ d¹/² E¹/³", "P d E", "P¹/² d¹/² E", "None", "P⁻⁵/⁶ d¹/² E¹/³", "Dimensional derivation", "Step 1: Use T = k P^a d^b E^c and solve equations for a;b;c.", 9),
        ("Which of the following has dimensions of [L]?", "h/mc", "h/m", "mc/h", "m/hc", "h/mc", "De Broglie wavelength", "Step 1: λ = h/p = h/mc. [ML²T⁻¹] / [M][LT⁻¹] = [L].", 9),
        ("The dimension of Resistance (R = V/I) is:", "ML²T⁻³A⁻²", "MLT⁻³A⁻²", "ML²T⁻²A⁻¹", "M⁻¹L⁻²T³A²", "ML²T⁻³A⁻²", "Ohm's Law", "Step 1: V = W/q = [ML²T⁻²]/[AT] = [ML²T⁻³A⁻¹]. R = V/I = [ML²T⁻³A⁻²].", 9),
        ("Solar constant is energy received per unit area per unit time. Its dimension is:", "MT⁻³", "ML²T⁻³", "MLT⁻²", "MT⁻²", "MT⁻³", "E / (A*t)", "Step 1: [ML²T⁻²] / ([L²][T]) = [MT⁻³].", 9),
        ("The dimension of 'b' in the relation E = (b - x²)/at is:", "L²", "L", "T", "LT⁻¹", "L²", "Homogeneity", "Step 1: b and x² must have same dimensions. [b] = [L²].", 9),
        ("Dimensions of 1/(μ₀ε₀) are:", "L²T⁻²", "L⁻²T²", "LT⁻¹", "L⁻¹T", "L²T⁻²", "Square of speed", "Step 1: c² = 1/(μ₀ε₀). Dimension is [LT⁻¹]² = [L²T⁻²].", 9),
        ("If velocity of light c; Planck's constant h and G are fundamental; then mass is:", "√(hc/G)", "√(G/hc)", "hcG", "√(hG/c³)", "√(hc/G)", "Planck mass", "Step 1: [M] = h^a c^b G^c. Solving gives a=1/2; b=1/2; c=-1/2.", 9),
        ("The ratio of dimensions of Electric Flux and Magnetic Flux is:", "LT⁻¹", "L⁻¹T", "T", "Dimensionless", "LT⁻¹", "E*A / B*A = E/B", "Step 1: E/B = velocity. Dimension is [LT⁻¹].", 9),
    ]

    return easy + medium + hard

if __name__ == "__main__":
    qs = gen_physical_quantities()
    write_csv('physical_quantities.csv', qs, "Physical Quantities", "neb_physical_quantities")
    print(f"Generated {len(qs)} questions in physical_quantities.csv")
