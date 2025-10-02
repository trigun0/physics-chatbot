from django.core.management.base import BaseCommand
from botapp.models import PredefinedAnswer

SAMPLE = [
    # --- Mechanics ---
    ("matter", "matter, mass, occupies space", "Matter is anything that has mass and occupies space."),
    ("atom", "atom", "An atom is the smallest unit of matter that retains the identity of an element."),
    ("molecule", "molecule", "A molecule is a group of two or more atoms bonded together."),
    ("mass", "mass", "Mass is the amount of matter in an object."),
    ("weight", "weight", "Weight is the force exerted on a body due to gravity."),
    ("inertia", "inertia", "Inertia is the tendency of an object to resist changes in its state of motion."),
    ("force", "force, push, pull", "Force is a push or pull that changes or tends to change the motion of a body."),
    ("newton's first law", "first law, inertia", "Newton's First Law: A body remains at rest or in uniform motion unless acted upon by an external force."),
    ("newton's second law", "second law, f=ma", "Newton's Second Law: Force equals mass times acceleration (F = ma)."),
    ("newton's third law", "third law, action reaction", "Newton's Third Law: For every action, there is an equal and opposite reaction."),
    ("friction", "friction", "Friction is the force opposing relative motion between two surfaces in contact."),
    ("gravity", "gravity", "Gravity is the force of attraction between two bodies with mass."),
    ("acceleration", "acceleration", "Acceleration is the rate of change of velocity with time."),
    ("velocity", "velocity", "Velocity is speed in a given direction."),
    ("speed", "speed", "Speed is the distance traveled per unit time."),
    ("displacement", "displacement", "Displacement is the shortest distance from the initial to the final position of a point."),
    ("distance", "distance", "Distance is the total length of the path traveled."),
    ("momentum", "momentum, p", "Momentum is the product of mass and velocity of a body (p = mv)."),
    ("impulse", "impulse", "Impulse is the product of force and the time for which it acts."),
    ("work", "work", "Work is done when a force causes displacement in its direction."),
    ("energy", "energy", "Energy is the capacity to do work."),
    ("power", "power", "Power is the rate of doing work."),
    ("kinetic energy", "kinetic energy", "Kinetic energy is energy possessed by a body due to motion."),
    ("potential energy", "potential energy", "Potential energy is stored energy possessed due to position or configuration."),
    ("law of conservation of energy", "conservation of energy", "Energy can neither be created nor destroyed; it only changes form."),
    ("torque", "torque", "Torque is the turning effect of a force."),
    ("angular momentum", "angular momentum", "Angular momentum is the product of moment of inertia and angular velocity."),
    ("circular motion", "circular motion", "Circular motion is motion of an object along the circumference of a circle."),
    ("centripetal force", "centripetal", "Centripetal force is the force directed towards the center that keeps a body in circular motion."),
    ("centrifugal force", "centrifugal", "Centrifugal force is the apparent force directed outward on a body in circular motion."),
    ("projectile motion", "projectile", "Projectile motion is motion of a body thrown with an initial velocity and subject only to gravity."),
    ("free fall", "free fall", "Free fall is the motion of a body under the influence of gravity alone."),
    ("simple harmonic motion", "shm", "Simple Harmonic Motion is periodic motion in which restoring force is proportional to displacement."),
    ("oscillation", "oscillation", "Oscillation is repetitive motion about a mean position."),
    ("frequency", "frequency", "Frequency is the number of oscillations per unit time."),
    ("time period", "time period", "Time period is the time taken for one complete oscillation."),
    ("amplitude", "amplitude", "Amplitude is the maximum displacement from equilibrium position."),
    ("wave", "wave", "A wave is a disturbance that transfers energy from one point to another."),
    ("transverse wave", "transverse wave", "In transverse waves, particles vibrate perpendicular to wave direction."),
    ("longitudinal wave", "longitudinal wave", "In longitudinal waves, particles vibrate parallel to wave direction."),
    ("sound wave", "sound wave", "Sound is a longitudinal mechanical wave that requires a medium to travel."),
    ("echo", "echo", "Echo is reflection of sound that reaches the ear after bouncing from a surface."),
    ("doppler effect", "doppler effect", "Doppler effect is the change in frequency of a wave due to relative motion of source and observer."),

    # --- Heat & Thermodynamics ---
    ("temperature", "temperature", "Temperature is the measure of the degree of hotness or coldness of a body."),
    ("heat", "heat", "Heat is energy transferred between bodies due to temperature difference."),
    ("specific heat", "specific heat", "Specific heat is the amount of heat required to raise temperature of unit mass by 1°C."),
    ("latent heat", "latent heat", "Latent heat is the heat required to change the state of a substance without changing temperature."),
    ("conduction", "conduction", "Conduction is transfer of heat through solids without movement of particles."),
    ("convection", "convection", "Convection is transfer of heat by movement of fluids."),
    ("radiation", "radiation", "Radiation is transfer of heat through electromagnetic waves."),
    ("first law of thermodynamics", "first law thermo", "The First Law: Energy cannot be created or destroyed, only transformed."),
    ("second law of thermodynamics", "second law thermo", "The Second Law: Heat flows spontaneously from hot to cold."),
    ("entropy", "entropy", "Entropy is a measure of disorder in a system."),
    ("thermal equilibrium", "thermal equilibrium", "When two bodies in contact have no heat flow, they are in thermal equilibrium."),

    # --- Electricity & Magnetism ---
    ("electric charge", "charge", "Electric charge is the property of matter that causes electrical interactions."),
    ("coulomb's law", "coulomb", "Coulomb's Law: Force between charges is proportional to product of charges and inversely proportional to square of distance."),
    ("electric field", "electric field", "Electric field is the force per unit positive charge."),
    ("electric potential", "electric potential", "Electric potential is work done per unit charge in bringing a charge from infinity."),
    ("capacitance", "capacitance", "Capacitance is the ability of a body to store charge."),
    ("current", "current", "Electric current is flow of electric charge."),
    ("resistance", "resistance", "Resistance is opposition offered to flow of current."),
    ("ohm's law", "ohm's law", "Ohm's Law: Current is directly proportional to voltage at constant resistance."),
    ("series circuit", "series", "In series, resistances add: R = R1 + R2 + ..."),
    ("parallel circuit", "parallel", "In parallel, reciprocals add: 1/R = 1/R1 + 1/R2 + ..."),
    ("magnetism", "magnetism", "Magnetism is a force due to motion of electric charges."),
    ("electromagnet", "electromagnet", "An electromagnet is a magnet created by current in a coil."),
    ("faraday's law", "faraday", "Faraday's Law: Induced emf is proportional to rate of change of magnetic flux."),
    ("lenz's law", "lenz", "Lenz's Law: Induced emf opposes the change producing it."),
    ("transformer", "transformer", "A transformer is a device to increase or decrease AC voltage."),
    ("electric power", "electric power", "Electric power is the rate of electrical energy consumption (P = VI)."),

    # --- Light & Optics ---
    ("light", "light", "Light is electromagnetic radiation visible to the human eye."),
    ("reflection", "reflection", "Reflection is bouncing back of light from a surface."),
    ("refraction", "refraction", "Refraction is bending of light as it passes from one medium to another."),
    ("snell's law", "snell", "Snell's Law: n1 sin θ1 = n2 sin θ2."),
    ("lens", "lens", "A lens is a transparent medium bounded by curved surfaces."),
    ("concave lens", "concave", "A concave lens diverges parallel rays of light."),
    ("convex lens", "convex", "A convex lens converges parallel rays of light."),
    ("mirror", "mirror", "A mirror reflects light; concave focuses, convex diverges."),
    ("prism", "prism", "A prism disperses white light into its component colors."),
    ("total internal reflection", "tir", "When light is incident at angle greater than critical, it reflects completely."),
    ("rainbow", "rainbow", "A rainbow is formed due to dispersion, refraction, and reflection of sunlight in water droplets."),

    # --- Modern Physics ---
    ("photoelectric effect", "photoelectric", "Emission of electrons from a surface when light falls on it."),
    ("quantum", "quantum", "Quantum is the smallest discrete amount of a physical property."),
    ("planck's constant", "planck", "Planck's constant is 6.63 × 10⁻³⁴ Js."),
    ("bohr model", "bohr", "Bohr model explains electrons orbit nucleus in fixed paths with quantized energy."),
    ("radioactivity", "radioactivity", "Radioactivity is spontaneous emission of radiation from unstable nuclei."),
    ("alpha particle", "alpha", "Alpha particle is a helium nucleus (2 protons, 2 neutrons)."),
    ("beta particle", "beta", "Beta particle is a high-energy electron or positron emitted during decay."),
    ("gamma ray", "gamma", "Gamma rays are high-energy electromagnetic waves emitted from nuclei."),
    ("half life", "half life", "Half-life is the time required for half the atoms of a radioactive sample to decay."),
    ("nuclear fission", "fission", "Nuclear fission is splitting of heavy nuclei into smaller nuclei releasing energy."),
    ("nuclear fusion", "fusion", "Nuclear fusion is combining light nuclei to form heavier nuclei releasing huge energy."),

    # --- Astronomy & Universe ---
    ("big bang", "big bang", "The Big Bang theory explains the origin of the universe from an initial singularity."),
    ("black hole", "black hole", "A black hole is a region of spacetime with gravity so strong that nothing can escape."),
    ("galaxy", "galaxy", "A galaxy is a system of stars, gas, and dust bound by gravity."),
    ("milky way", "milky way", "The Milky Way is the galaxy that contains our solar system."),
    ("universe", "universe", "The universe is everything that exists: matter, energy, space, and time."),
    ("solar system", "solar system", "The Solar System consists of the Sun and celestial objects bound to it."),
    ("planet", "planet", "A planet is a celestial body orbiting a star, massive enough to be rounded by gravity."),
    ("star", "star", "A star is a luminous sphere of plasma held together by gravity."),
    ("sun", "sun", "The Sun is the star at the center of the Solar System."),
    ("comet", "comet", "A comet is an icy body that releases gas and dust forming a glowing tail."),
    ("asteroid", "asteroid", "An asteroid is a small rocky object orbiting the sun."),
    ("satellite", "satellite", "A satellite is a body that orbits a planet."),
]

class Command(BaseCommand):
    help = "Seed the database with common physics Q&A entries."

    def handle(self, *args, **options):
        for question, keywords, answer in SAMPLE:
            obj, created = PredefinedAnswer.objects.update_or_create(
                question=question,
                defaults={"keywords": keywords, "answer": answer}
            )
            verb = "Created" if created else "Updated"
            self.stdout.write(f"{verb}: {question}")
        self.stdout.write(self.style.SUCCESS("Seeding complete."))
