import csv
import random
import math

def clean(text):
    return str(text).replace(",", ";")

def generate_mcqs():
    topic = "Newton's Laws and Friction"
    topic_unique = "neb_newtons_laws"
    rating = 3
    
    questions = []
    
    resources = [
        "https://www.youtube.com/watch?v=kYI9_V770vM", # Physics Wallah Newton's Laws
        "https://www.youtube.com/watch?v=8mI6I0o6pS4", # Khan Academy Newton's Laws
        "https://www.youtube.com/watch?v=fPj8t7-S7o8", # Friction Physics Wallah
        "https://www.youtube.com/watch?v=0_THeR_1_jM"  # Nepali Physics Channel (example)
    ]

    # --- EASY QUESTIONS (40) - Difficulty 2 ---
    easy_templates = [
        # 1st Law & Inertia
        ("Newton's first law of motion defines:", "Force", "Inertia", "Both Force and Inertia", "Momentum", "Both Force and Inertia", "It gives definition of force and property of inertia", "Newton's first law states that every body continues in its state of rest or uniform motion unless acted upon by a force. This defines force qualitatively and describes inertia."),
        ("Inertia of a body is directly proportional to its:", "Velocity", "Acceleration", "Mass", "Force", "Mass", "More mass means more inertia", "Inertia is the inherent property of a body to resist change in its state. It depends solely on the mass of the body."),
        ("A passenger in a moving bus is thrown forward when the bus suddenly stops. This is due to:", "Inertia of rest", "Inertia of motion", "Inertia of direction", "Momentum", "Inertia of motion", "The body wants to keep moving", "The passenger's lower body stops with the bus; but the upper body continues to move forward due to inertia of motion."),
        ("The property of a body by virtue of which it opposes any change in its state of rest or uniform motion is:", "Momentum", "Force", "Inertia", "Acceleration", "Inertia", "Think about resistance to change", "Inertia is the tendency of an object to resist changes in its state of motion."),
        ("Which law of motion is also called the Law of Inertia?", "First Law", "Second Law", "Third Law", "Fourth Law", "First Law", "Named after the property it describes", "Newton's First Law describes the property of inertia; hence it's called the Law of Inertia."),
        
        # 2nd Law Basic
        ("The rate of change of linear momentum is equal to:", "Work done", "Applied force", "Impulse", "Power", "Applied force", "F = dp/dt", "According to Newton's second law; the rate of change of momentum is directly proportional to the applied force; F = Δp/Δt."),
        ("The SI unit of momentum is:", "kg ms⁻²", "kg ms⁻¹", "Newton", "Joule", "kg ms⁻¹", "p = mv", "Momentum p = mass (kg) × velocity (ms⁻¹); so units are kg ms⁻¹."),
        ("A force of 10 N acts on a mass of 2 kg. The acceleration produced is:", "20 ms⁻²", "5 ms⁻²", "0.2 ms⁻²", "12 ms⁻²", "5 ms⁻²", "Use F = ma", "a = F/m = 10/2 = 5 ms⁻²."),
        ("The product of force and time for which it acts is called:", "Momentum", "Work", "Impulse", "Power", "Impulse", "J = F × Δt", "Impulse is defined as the product of the average force and the time interval during which it acts."),
        ("Impulse has the same units as:", "Force", "Momentum", "Energy", "Power", "Momentum", "Impulse-Momentum Theorem", "Impulse J = Δp (Change in momentum). Therefore; they share the same units: kg ms⁻¹ or Ns."),
        
        # 3rd Law
        ("To every action; there is an equal and opposite reaction. This is Newton's:", "First Law", "Second Law", "Third Law", "Law of Gravitation", "Third Law", "Action-Reaction pair", "This is the fundamental statement of Newton's Third Law of Motion."),
        ("Action and reaction forces act on:", "The same body", "Different bodies", "Horizontal planes only", "Vertical planes only", "Different bodies", "They never cancel each other out", "Action and reaction forces always act on two different objects simultaneously."),
        ("A swimmer pushes the water backwards to move forward. This is an example of:", "First Law", "Second Law", "Third Law", "Conservation of Energy", "Third Law", "Push and push back", "The swimmer exerts a force on the water (action); and the water exerts an equal and opposite force on the swimmer (reaction)."),
        ("Rocket propulsion is based on the principle of conservation of:", "Mass", "Linear momentum", "Energy", "Angular momentum", "Linear momentum", "Exhaust gases push rocket", "The backward momentum of exhaust gases equals the forward momentum gained by the rocket; conserving total linear momentum."),
        ("The recoil of a gun is an application of:", "First Law", "Second Law", "Third Law", "None", "Third Law", "Bullet goes front; gun goes back", "The force exerted on the bullet (action) results in an equal and opposite force on the gun (reaction)."),
        
        # Friction Easy
        ("Which of the following is the self-adjusting force?", "Static friction", "Kinetic friction", "Limiting friction", "Rolling friction", "Static friction", "It changes with applied force", "Static friction adjusts its magnitude and direction to balance the applied force up to its limiting value."),
        ("The maximum value of static friction is called:", "Kinetic friction", "Rolling friction", "Limiting friction", "Normal reaction", "Limiting friction", "It's the limit of static friction", "Limiting friction is the maximum static friction that acts when a body is just about to slide."),
        ("The coefficient of friction depends on:", "Area of contact", "Nature of surfaces", "Applied force", "Velocity", "Nature of surfaces", "Material property", "Coefficient of friction μ depends on the materials and roughness of the surfaces in contact; not on the area of contact."),
        ("Which type of friction is generally the smallest?", "Static friction", "Limiting friction", "Sliding friction", "Rolling friction", "Rolling friction", "Wheels make it easier", "Rolling friction is much smaller than sliding or static friction; which is why wheels are used for transport."),
        ("Friction is a:", "Conservative force", "Non-conservative force", "Pseudo force", "Fundamental force", "Non-conservative force", "Energy is dissipated as heat", "Friction converts mechanical energy into heat energy; and the work done depends on the path; making it non-conservative."),
        
        # Lift / Weight
        ("A person standing in a lift moving with constant velocity feels an apparent weight:", "More than real weight", "Less than real weight", "Equal to real weight", "Zero", "Equal to real weight", "a = 0", "When acceleration is zero; the normal reaction R = mg; so apparent weight equals real weight."),
        ("If a lift falls freely; the apparent weight of a person inside is:", "mg", "2mg", "Zero", "mg/2", "Zero", "a = g", "In free fall; R = m(g - g) = 0. This is the state of weightlessness."),
        ("The unit of coefficient of friction is:", "Newton", "ms⁻¹", "kg", "Unitless", "Unitless", "μ = F/R", "μ is the ratio of two forces (Frictional force / Normal reaction); so it has no units."),
        
        # Concurrent / Torque
        ("Two forces of 3 N and 4 N act at 90° to each other. The resultant is:", "7 N", "1 N", "5 N", "12 N", "5 N", "√ (3² + 4²)", "R = √ (3² + 4²) = √ (9 + 16) = √ 25 = 5 N."),
        ("The turning effect of a force is called:", "Work", "Power", "Torque", "Impulse", "Torque", "Moment of force", "Torque (or moment of force) is the measure of the force's tendency to rotate an object about an axis."),
        ("The SI unit of torque is:", "Nm", "N/m", "kgm/s", "Joule", "Nm", "τ = r × F", "Torque is product of distance (m) and force (N); hence Nm."),
        
        # Friction Necessary Evil
        ("Friction is called a 'necessary evil' because:", "It wastes energy but is needed for motion", "It is always harmful", "It is always helpful", "It depends on mass", "It wastes energy but is needed for motion", "We can't walk without it but it causes wear and tear", "Friction is necessary for activities like walking and braking; but it is an 'evil' because it causes energy loss and wear and tear."),
        ("Walking on ice is difficult because:", "Friction is high", "Friction is very low", "Ice is cold", "Mass increases", "Friction is very low", "Need grip to push back", "Ice has a very smooth surface; leading to a low coefficient of friction; making it hard to get the necessary reaction force to walk."),
        
        # More 2nd Law
        ("Force is a measure of:", "Inertia", "Change in momentum", "Rate of change of momentum", "Velocity", "Rate of change of momentum", "F = dp/dt", "Force is quantitatively defined by Newton's Second Law as the rate at which momentum changes with time."),
        ("If the mass of a body is doubled while the force remains constant; the acceleration becomes:", "Double", "Half", "Four times", "Remains same", "Half", "a = F/m", "Since acceleration is inversely proportional to mass (a ∝ 1/m); doubling mass halves the acceleration."),
        ("A body of mass 5 kg moves with a constant velocity of 10 ms⁻¹. The net force acting on it is:", "50 N", "2 N", "Zero", "0.5 N", "Zero", "Constant velocity means a=0", "According to Newton's first law; if velocity is constant; acceleration is zero; and thus net force F = ma = 0."),
        ("The direction of impulse is:", "Same as force", "Opposite to force", "Perpendicular to force", "Random", "Same as force", "J = FΔt", "Impulse is a vector quantity and its direction is the same as the direction of the applied force."),
        
        # Misc
        ("A horse pulls a cart. The force that helps the horse to move forward is the force exerted by:", "The cart on the horse", "The ground on the horse", "The ground on the cart", "The horse on the ground", "The ground on the horse", "Reaction from the ground", "The horse pushes the ground backwards; and the ground exerts an equal and opposite reaction force forward on the horse."),
        ("When a bullet is fired from a gun; the gun recoils. The mass of the gun is much greater than the bullet; so the recoil velocity is:", "Greater than bullet velocity", "Smaller than bullet velocity", "Equal to bullet velocity", "Zero", "Smaller than bullet velocity", "Conservation of momentum: MV + mv = 0", "mv = -MV. Since M >> m; V must be << v to conserve momentum."),
        ("Angle of friction θ is related to coefficient of friction μ as:", "μ = sinθ", "μ = cosθ", "μ = tanθ", "μ = cotθ", "μ = tanθ", "Definition of angle of friction", "The tangent of the angle of friction is equal to the coefficient of static friction."),
        ("Angle of repose is the angle of an inclined plane at which a body placed on it:", "Starts moving with acceleration", "Just begins to slide", "Remains at rest permanently", "Moves with constant velocity", "Just begins to slide", "Limiting case", "Angle of repose is the maximum angle of tilt at which an object remains stationary on an inclined plane."),
        ("For a body on a horizontal surface; the normal reaction is equal to:", "mg sinθ", "mg cosθ", "mg", "μmg", "mg", "Vertical equilibrium", "On a horizontal surface with no other vertical forces; the normal reaction R balances the weight W = mg."),
        ("Centripetal force is always directed:", "Away from center", "Towards the center", "Tangential to path", "Upwards", "Towards the center", "Center-seeking force", "Centripetal force is required to keep a body in a circular path and always points toward the center of rotation."),
        ("The force of friction between two surfaces in contact does NOT depend on:", "Nature of surfaces", "Normal reaction", "Area of contact", "Roughness", "Area of contact", "Standard law of friction", "Friction is independent of the apparent area of contact between the surfaces."),
        ("Which of the following is a non-contact force?", "Frictional force", "Tension in string", "Gravitational force", "Air resistance", "Gravitational force", "Acts over a distance", "Gravity acts between masses without requiring physical contact; unlike friction or tension.")
    ]

    # --- MEDIUM QUESTIONS (40) - Difficulty 5 ---
    med_templates = [
        # Calculations
        ("A machine gun fires 20 bullets per second; each of mass 50 g with a velocity of 1000 ms⁻¹. The force required to hold the gun is:", "1000 N", "2000 N", "500 N", "100 N", "1000 N", "F = n × m × v", "Mass per bullet m = 0.05 kg. Velocity v = 1000 ms⁻¹. Number n = 20. Force F = Δp/Δt = n·m·v = 20 × 0.05 × 1000 = 1000 N."),
        ("A body of mass 2 kg is sliding on a horizontal surface with a coefficient of friction 0.5. The frictional force is (g = 10 ms⁻²):", "10 N", "20 N", "5 N", "1 N", "10 N", "F = μR", "R = mg = 2 × 10 = 20 N. F = μR = 0.5 × 20 = 10 N."),
        ("The apparent weight of a 60 kg man in a lift moving upwards with an acceleration of 2 ms⁻² is (g = 10 ms⁻²):", "480 N", "720 N", "600 N", "120 N", "720 N", "R = m(g + a)", "Apparent weight R = m(g + a) = 60(10 + 2) = 60 × 12 = 720 N."),
        ("The apparent weight of a 60 kg man in a lift moving downwards with an acceleration of 2 ms⁻² is (g = 10 ms⁻²):", "480 N", "720 N", "600 N", "120 N", "480 N", "R = m(g - a)", "Apparent weight R = m(g - a) = 60(10 - 2) = 60 × 8 = 480 N."),
        ("A 1000 kg rocket consumes 50 kg of fuel per second. If the exhaust velocity of gases is 1000 ms⁻¹; the thrust on the rocket is:", "50000 N", "1000 N", "5000 N", "20000 N", "50000 N", "F = v(dm/dt)", "Thrust F = u(dm/dt) = 1000 × 50 = 50000 N."),
        ("Two masses 4 kg and 6 kg are connected by a string passing over a frictionless pulley. The acceleration of the system is (g = 10 ms⁻²):", "2 ms⁻²", "10 ms⁻²", "5 ms⁻²", "1 ms⁻²", "2 ms⁻²", "a = (m2-m1)g/(m1+m2)", "a = (6 - 4) × 10 / (6 + 4) = 2 × 10 / 10 = 2 ms⁻²."),
        ("In the above pulley system; the tension in the string is:", "24 N", "48 N", "60 N", "40 N", "48 N", "T = 2m1m2g/(m1+m2)", "T = 2 × 4 × 6 × 10 / (4 + 6) = 480 / 10 = 48 N."),
        ("A force of 5 N gives a mass m₁ an acceleration of 10 ms⁻² and a mass m₂ an acceleration of 20 ms⁻². If both are tied together; the acceleration is:", "30 ms⁻²", "15 ms⁻²", "6.67 ms⁻²", "10 ms⁻²", "6.67 ms⁻²", "m = m1 + m2", "m1 = 5/10 = 0.5 kg. m2 = 5/20 = 0.25 kg. Total M = 0.75 kg. a = F/M = 5/0.75 = 6.67 ms⁻²."),
        ("A block of mass 10 kg is on a rough horizontal surface (μ = 0.6). A horizontal force of 50 N is applied. The frictional force is:", "60 N", "50 N", "10 N", "100 N", "50 N", "F cannot exceed applied force for static", "Limiting friction f_max = μmg = 0.6 × 10 × 10 = 60 N. Since applied force 50 N < 60 N; the friction is static and equal to applied force; i.e.; 50 N."),
        ("A cricket ball of mass 150 g moving at 20 ms⁻¹ is caught by a player in 0.1 s. The force exerted by the ball is:", "30 N", "300 N", "3 N", "1.5 N", "30 N", "F = Δp/Δt", "Δp = m(v-u) = 0.150 × (0 - 20) = -3 kgms⁻¹. Force = |Δp/Δt| = 3 / 0.1 = 30 N."),
        ("A block is sliding down an inclined plane of 30° with constant velocity. The coefficient of kinetic friction is:", "√3", "1/√3", "0.5", "1", "1/√3", "μ = tanθ", "For constant velocity down a plane; μ = tanθ. tan(30°) = 1/√3."),
        ("A body of mass 5 kg is suspended by a spring balance in a lift. The lift goes up with an acceleration of 2 ms⁻². The reading is:", "5 kg", "6 kg", "4 kg", "7 kg", "6 kg", "Reading = m(g+a)/g", "Apparent weight = 5(10+2) = 60 N. Reading in kg = 60/10 = 6 kg."),
        ("A force F = 2i + 3j + 4k N acts on a body and displaces it by S = 3i + 2j + 1k m. The work done is:", "16 J", "10 J", "20 J", "15 J", "16 J", "W = F · S", "W = (2×3) + (3×2) + (4×1) = 6 + 6 + 4 = 16 J."),
        ("Two forces of 10 N and 6 N act on a body. The direction of the forces can be anything. The maximum and minimum resultant forces are:", "16 N and 4 N", "10 N and 6 N", "60 N and 1.6 N", "16 N and 10 N", "16 N and 4 N", "Rmax = A+B; Rmin = |A-B|", "Rmax = 10 + 6 = 16 N. Rmin = 10 - 6 = 4 N."),
        ("A car of mass 1000 kg is moving at 72 km/h. If it is stopped in 10 m; the braking force is:", "20000 N", "10000 N", "40000 N", "5000 N", "20000 N", "v² = u² + 2as; F = ma", "u = 72 km/h = 20 ms⁻¹. v = 0. s = 10. a = (v²-u²)/2s = -400/20 = -20 ms⁻². F = 1000 × 20 = 20000 N."),
        ("The work done by a couple of magnitude 10 Nm in rotating a body through 2 rotations is:", "20 J", "40π J", "10π J", "20π J", "40π J", "W = Torque × θ", "θ = 2 × 2π = 4π rad. W = τθ = 10 × 4π = 40π J."),
        ("A 2 kg block is placed on a 30° incline. If μ = 0.5; the acceleration of the block is (g = 10 ms⁻²):", "0.67 ms⁻²", "5 ms⁻²", "4.33 ms⁻²", "Zero", "0.67 ms⁻²", "a = g(sinθ - μcosθ)", "a = 10(sin30 - 0.5 cos30) = 10(0.5 - 0.5 × 0.866) = 10(0.5 - 0.433) = 10 × 0.067 = 0.67 ms⁻²."),
        ("An impulse of 6 Ns acts on a body of mass 2 kg initially at rest. The final velocity is:", "3 ms⁻¹", "12 ms⁻¹", "1.5 ms⁻¹", "6 ms⁻¹", "3 ms⁻¹", "J = mΔv", "6 = 2 × (v - 0) => v = 3 ms⁻¹."),
        ("Three concurrent forces are in equilibrium. If two forces are 3 N and 4 N at 90°; the third force must be:", "7 N", "5 N", "1 N", "12 N", "5 N", "Sum of forces = 0", "Resultant of 3N and 4N is 5N. To balance it; the third force must be 5N in the opposite direction."),
        ("A rope of length 5 m is kept on frictionless surface and a force of 5 N is applied at one end. Tension at 1 m from the end is:", "4 N", "1 N", "5 N", "Zero", "4 N", "T = F(L-x)/L", "Acceleration a = F/M. Tension at distance x from force is T = (M - m_x)a = (L-x) × (F/L) = 5(5-1)/5 = 4 N."),
        ("The angle between two forces (P+Q) and (P-Q) such that the resultant is √(3P²+Q²) is:", "30°", "45°", "60°", "90°", "60°", "R² = A² + B² + 2AB cosθ", "3P²+Q² = (P+Q)² + (P-Q)² + 2(P²-Q²)cosθ = 2P²+2Q² + 2(P²-Q²)cosθ. P²-Q² = 2(P²-Q²)cosθ => cosθ = 1/2 => θ = 60°."),
        ("A block of mass M is pulled by a force F at an angle θ with the horizontal. The normal reaction R is:", "Mg", "Mg - F sinθ", "Mg + F sinθ", "F cosθ", "Mg - F sinθ", "Vertical equilibrium", "R + F sinθ = Mg => R = Mg - F sinθ."),
        ("In the case of 'pulling' a lawn roller compared to 'pushing'; the normal reaction is:", "Greater", "Smaller", "Same", "Zero", "Smaller", "Vertical component of force", "Pulling has a vertical upward component reducing R; Pushing has a vertical downward component increasing R. Smaller R means smaller friction."),
        ("If the coefficient of static friction is μ; the maximum angle of an incline for a block to remain at rest is:", "sin⁻¹(μ)", "cos⁻¹(μ)", "tan⁻¹(μ)", "tan(μ)", "tan⁻¹(μ)", "Angle of repose", "The angle of repose α satisfies tanα = μ; so α = tan⁻¹(μ)."),
        ("A body of mass 10 kg is kept on a rough horizontal surface. If a force of 20 N is just enough to move it; μ is (g=10):", "0.1", "0.2", "0.5", "0.4", "0.2", "μ = F/R", "R = mg = 100 N. μ = F/R = 20/100 = 0.2."),
        ("A bullet of mass 10 g is fired into a wooden block and comes to rest after penetrating 5 cm. If velocity was 100 ms⁻¹; force is:", "1000 N", "100 N", "500 N", "2000 N", "1000 N", "Work-Energy or Kinematics", "0 - u² = 2as => -10000 = 2 × a × 0.05 => a = -100000 ms⁻². F = ma = 0.01 × 100000 = 1000 N."),
        ("The ratio of limiting friction to normal reaction is called:", "Coefficient of friction", "Angle of friction", "Angle of repose", "Impulse", "Coefficient of friction", "Definition of μ", "By definition; μ = F_limiting / R."),
        ("A block of mass 2 kg is on a floor. μs = 0.4. A horizontal force of 2.5 N is applied. Acceleration is:", "1.25 ms⁻²", "Zero", "0.5 ms⁻²", "5 ms⁻²", "Zero", "Check if applied force > limiting friction", "f_max = 0.4 × 2 × 10 = 8 N. Since 2.5 N < 8 N; the block does not move. a = 0."),
        ("Two blocks of masses 2 kg and 3 kg are in contact on a frictionless table. A force of 10 N is applied on 2 kg. Contact force is:", "6 N", "4 N", "10 N", "2 N", "6 N", "F_contact = m2 × a", "Total a = 10 / (2+3) = 2 ms⁻². Contact force on 3 kg = m2 × a = 3 × 2 = 6 N."),
        ("A bird is in a wire cage hanging from a spring balance. If the bird starts flying; the reading of the balance:", "Increases", "Decreases", "Remains same", "Becomes zero", "Remains same", "Closed system", "The bird pushes the air down to fly; and this force is transmitted to the cage floor. Total weight remains the same in a closed cage."),
        ("A force of 12 N and 5 N are acting on a particle. The resultant cannot be:", "13 N", "17 N", "7 N", "18 N", "18 N", "Range is |A-B| to A+B", "Range = [12-5; 12+5] = [7; 17]. 18 N is outside this range."),
        ("Which of the following is correct for friction?", "Static > Limiting > Kinetic", "Limiting > Static > Kinetic", "Limiting > Kinetic > Rolling", "Rolling > Kinetic > Limiting", "Limiting > Kinetic > Rolling", "Compare magnitudes", "Limiting is max static. Kinetic is usually less than limiting. Rolling is the least."),
        ("A force of 100 N is applied to a body of mass 20 kg for 5 s. The change in momentum is:", "500 kgms⁻¹", "20 kgms⁻¹", "4 kgms⁻¹", "2500 kgms⁻¹", "500 kgms⁻¹", "Δp = F × Δt", "Δp = 100 × 5 = 500 kgms⁻¹."),
        ("The angle of friction is 30°. The coefficient of friction is:", "1/√3", "√3", "0.5", "0.866", "1/√3", "μ = tanθ", "μ = tan(30°) = 1/√3."),
        ("A lift is accelerating down at 10 ms⁻². A person of mass 50 kg inside will feel a weight of (g=10):", "500 N", "1000 N", "Zero", "250 N", "Zero", "R = m(g-a)", "R = 50(10 - 10) = 0 N."),
        ("The tension in a string holding a 5 kg mass in a lift accelerating up at 2 ms⁻¹ is:", "60 N", "40 N", "50 N", "10 N", "60 N", "T = m(g+a)", "T = 5(10 + 2) = 60 N."),
        ("A block of 5 kg is on a 45° incline. If it is just about to slide; μ is:", "1", "0.5", "0.707", "1.414", "1", "μ = tanθ", "μ = tan(45°) = 1."),
        ("If a body of mass 10 kg is moving with velocity 5 ms⁻¹; its momentum is:", "50 kgms⁻¹", "2 kgms⁻¹", "0.5 kgms⁻¹", "500 kgms⁻¹", "50 kgms⁻¹", "p = mv", "p = 10 × 5 = 50 kgms⁻¹."),
        ("A force of 10 N acts on a body for 0.1 s. The impulse is:", "1 Ns", "100 Ns", "10 Ns", "0.1 Ns", "1 Ns", "J = FΔt", "J = 10 × 0.1 = 1 Ns."),
        ("A vector has magnitude 5 and direction East. Another has magnitude 5 and direction North. Resultant is:", "5√2 North-East", "10 North-East", "Zero", "5 North-West", "5√2 North-East", "Pythagoras and direction", "Magnitude = √(5² + 5²) = 5√2. Direction is exactly between North and East.")
    ]

    # --- HARD QUESTIONS (20) - Difficulty 9 ---
    hard_templates = [
        ("A block of mass m is placed on a rough surface with μ. A force F is applied at an angle θ. The minimum force required to move it is:", "μmg / (cosθ + μsinθ)", "μmg / (sinθ + μcosθ)", "μmg", "mg / (μcosθ + sinθ)", "μmg / (cosθ + μsinθ)", "F cosθ = μ(mg - F sinθ)", "For motion; F cosθ ≥ μ(mg - F sinθ) => F(cosθ + μsinθ) ≥ μmg => F_min = μmg / (cosθ + μsinθ)."),
        ("To move the block in the previous question with the absolute minimum force; the angle θ should be:", "tan⁻¹(μ)", "cot⁻¹(μ)", "sin⁻¹(μ)", "45°", "tan⁻¹(μ)", "Maximize denominator", "Denominator is cosθ + μsinθ. Its max occurs at d/dθ = 0 => -sinθ + μcosθ = 0 => tanθ = μ."),
        ("A balloon of mass M is descending with acceleration a. How much mass should be removed so it ascends with acceleration a?", "2Ma / (g+a)", "Ma / (g+a)", "2Ma / (g-a)", "Ma / (g-a)", "2Ma / (g+a)", "Mg - B = Ma and B - (M-m)g = (M-m)a", "From (1) B = M(g-a). Put in (2): M(g-a) - Mg + mg = Ma - ma => mg + ma = 2Ma => m = 2Ma / (g+a)."),
        ("Three blocks A; B; C of masses 4; 2; 1 kg are in contact. A force of 14 N is applied on A. The force between B and C is:", "2 N", "4 N", "6 N", "8 N", "2 N", "F_bc = m_c × a", "Total mass = 7 kg. a = 14/7 = 2 ms⁻². Force on C by B = m_c × a = 1 × 2 = 2 N."),
        ("A 600 kg rocket is set for vertical firing. If the exhaust speed is 1000 ms⁻¹; the mass of gas ejected per second to give an initial upward acceleration of 20 ms⁻² is:", "18 kg/s", "6 kg/s", "12 kg/s", "24 kg/s", "18 kg/s", "v(dm/dt) - Mg = Ma", "u(dm/dt) = M(g + a) = 600(10 + 20) = 18000. dm/dt = 18000 / 1000 = 18 kg/s."),
        ("A block of mass m is held against a vertical wall by applying a horizontal force F. If μ is the coefficient of friction; the minimum F is:", "mg / μ", "μmg", "mg", "Zero", "mg / μ", "Friction balances weight", "F_friction = μF. For equilibrium; μF = mg => F = mg / μ."),
        ("A disc of mass 1 kg is kept floating in air by firing bullets of mass 0.05 kg each vertically at it at 10 ms⁻¹ at 10 bullets/s. If bullets rebound with same speed; the weight of the disc is balanced by force:", "10 N", "1 N", "5 N", "20 N", "10 N", "F = n × 2mv", "F = n × Δp = 10 × (0.05 × 10 - (-0.05 × 10)) = 10 × 1 = 10 N. This balances the disc weight."),
        ("A block is placed on an inclined plane. As the angle θ is increased; the block begins to slide at θ = 30°. If it then slides 4 m in 2 s; μk is:", "0.51", "0.45", "0.33", "0.6", "0.33", "s = 0.5 a t²; a = g(sinθ - μk cosθ)", "4 = 0.5 × a × 4 => a = 2 ms⁻². 2 = 10(sin30 - μk cos30) = 10(0.5 - 0.866μk) => 0.2 = 0.5 - 0.866μk => 0.866μk = 0.3 => μk = 0.346 approx 0.33."),
        ("A mass of 3 kg is attached to a string of length 1 m and whirled in a vertical circle. The minimum tension at the top is:", "Zero", "30 N", "60 N", "90 N", "Zero", "Critical velocity at top", "At the minimum speed at the top (v = √gr); the tension becomes zero and gravity alone provides centripetal force."),
        ("Two masses m₁ and m₂ (m₁ > m₂) are connected by a string over a pulley. If the pulley is accelerated upwards with acceleration A; the acceleration of m₁ relative to the pulley is:", "(m1-m2)(g+A)/(m1+m2)", "(m1-m2)g/(m1+m2)", "(m1+m2)(g+A)/(m1-m2)", "Zero", "(m1-m2)(g+A)/(m1+m2)", "Effective gravity g' = g+A", "In the accelerated frame of the pulley; effective gravity is g' = g + A. The relative acceleration is (m1-m2)g'/(m1+m2)."),
        ("A block of mass 2 kg is placed on the floor of a lift accelerating up at 2 ms⁻². If μ = 0.4; the horizontal force needed to just move the block is:", "9.6 N", "8 N", "4.8 N", "12 N", "9.6 N", "F = μ m(g+a)", "Normal reaction R = m(g+a) = 2(10 + 2) = 24 N. F = μR = 0.4 × 24 = 9.6 N."),
        ("A 100 kg man is on a ladder of 20 kg. If he climbs up with an acceleration of 1 ms⁻²; the tension in the rope holding the ladder is:", "1320 N", "1300 N", "1220 N", "1400 N", "1300 N", "T - (M+m)g = m_man × a", "T = m_ladder(g) + m_man(g+a) = 20(10) + 100(11) = 1300 N."),
        ("A block of mass m rests on a rough horizontal surface with μ. The minimum force to just pull it is:", "mg sinθ", "μmg / √(1+μ²)", "μmg", "mg / μ", "μmg / √(1+μ²)", "F_min at θ = tan⁻¹μ", "F = μmg / (cosθ + μsinθ). For max denominator; cosθ + μsinθ = √(1+μ²). So F_min = μmg / √(1+μ²)."),
        ("Two masses 10 kg and 20 kg are connected by a string on a smooth horizontal table. A force of 60 N is applied on 20 kg. Tension is:", "20 N", "40 N", "60 N", "10 N", "20 N", "T = m1 × a", "a = 60 / (10 + 20) = 2 ms⁻². Tension pulls the 10 kg mass; so T = 10 × 2 = 20 N."),
        ("In a rocket; fuel burns at 0.1 kg/s and is ejected at 500 ms⁻¹. If rocket mass is 2 kg; acceleration is (g=10):", "15 ms⁻²", "25 ms⁻²", "5 ms⁻²", "Zero", "15 ms⁻²", "ma = Thrust - mg", "Thrust = 500 × 0.1 = 50 N. 2a = 50 - 20 = 30 => a = 15 ms⁻²."),
        ("A block of 5 kg is on a 30° incline (μ=0.1). What force parallel to the incline is needed to pull it UP with a=2 ms⁻²?", "33.3 N", "39.3 N", "25 N", "44.3 N", "39.3 N", "F = mg sinθ + μmg cosθ + ma", "F = 50 sin30 + 0.1 × 50 cos30 + 5 × 2 = 25 + 4.33 + 10 = 39.33 N."),
        ("A chain of length L and mass M is on a table with 1/n part hanging. If it is just about to slide; μ is:", "1 / (n-1)", "1 / n", "n / (n-1)", "1 / (n+1)", "1 / (n-1)", "μ(M_table)g = M_hanging g", "Hanging mass m = M/n. Table mass = M - M/n = M(n-1)/n. μ M(n-1)/n = M/n => μ(n-1) = 1 => μ = 1/(n-1)."),
        ("A block is sliding down a 30° incline with a=g/4. The coefficient of kinetic friction is:", "1 / (2√3)", "√3 / 2", "1 / √3", "0.5", "1 / (2√3)", "a = g sinθ - μg cosθ", "g/4 = g(0.5 - μ × 0.866) => 0.25 = 0.5 - 0.866μ => 0.866μ = 0.25 => μ = 0.25/0.866 = 0.288 = 1/(2√3)."),
        ("A 40 kg boy climbs a rope which can withstand 600 N. Maximum acceleration he can have is:", "5 ms⁻²", "10 ms⁻²", "15 ms⁻²", "2 ms⁻²", "5 ms⁻²", "T_max = m(g+a)", "600 = 40(10 + a) => 15 = 10 + a => a = 5 ms⁻²."),
        ("A man of 80 kg is on a lift which is ascending with a = 5 ms⁻². The force exerted by the man on the floor is:", "1200 N", "800 N", "400 N", "1600 N", "1200 N", "R = m(g+a)", "R = 80(10 + 5) = 80 × 15 = 1200 N.")
    ]
    
    # Assembly
    questions = []
    
    # 40 Easy
    for i, t in enumerate(easy_templates):
        t_list = [clean(x) for x in t]
        while len(t_list) < 8:
            t_list.append("")
        questions.append([i+1, topic, topic_unique] + t_list + [2, random.choice(resources), rating])
    
    # 40 Medium
    for i, t in enumerate(med_templates):
        t_list = [clean(x) for x in t]
        while len(t_list) < 8:
            t_list.append("")
        questions.append([len(questions)+1, topic, topic_unique] + t_list + [5, random.choice(resources), rating])
        
    # 20 Hard
    for i, t in enumerate(hard_templates):
        t_list = [clean(x) for x in t]
        while len(t_list) < 8:
            t_list.append("")
        questions.append([len(questions)+1, topic, topic_unique] + t_list + [9, random.choice(resources), rating])

    return questions

def save_to_csv(questions):
    header = ["id", "topic", "topic_unique", "question", "answer1", "answer2", "answer3", "answer4", "correct_answer", "hint", "explaination", "difficulty_level", "resources", "rating"]
    with open("/home/pm/mcq/newtons_laws.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(questions)

if __name__ == "__main__":
    qs = generate_mcqs()
    save_to_csv(qs)
    print(f"Generated {len(qs)} MCQs.")
