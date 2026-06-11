# ============================================
# BEAM DEFLECTION CALCULATOR
# Made by: Varsha R
# Mechanical Engineering Project
# ============================================

# Material properties (Young's Modulus in GPa)
materials = {
    "1": {"name": "Structural Steel",   "E": 200},
    "2": {"name": "Aluminium Alloy",    "E": 69},
    "3": {"name": "Copper",             "E": 110},
    "4": {"name": "Titanium",           "E": 116},
    "5": {"name": "Cast Iron",          "E": 100},
}

print("=" * 50)
print("   BEAM DEFLECTION CALCULATOR")
print("   Simply Supported Beam - Point Load")
print("=" * 50)

# Step 1: Choose material
print("\nAvailable Materials:")
for key, mat in materials.items():
    print(f"  {key}. {mat['name']}  (E = {mat['E']} GPa)")

choice = input("\nEnter material number (1-5): ")
material = materials[choice]
E = material["E"] * 1e9  # Convert GPa to Pa

# Step 2: Enter beam details
print(f"\nYou selected: {material['name']}")
L = float(input("Enter beam length in meters (e.g. 2.5): "))
F = float(input("Enter point load in Newtons (e.g. 1000): "))
b = float(input("Enter beam width in mm (e.g. 50): ")) / 1000
h = float(input("Enter beam height in mm (e.g. 100): ")) / 1000

# Step 3: Calculate
I = (b * h**3) / 12
deflection = (F * L**3) / (48 * E * I)
deflection_mm = deflection * 1000
stress = (F * L) / (4 * (b * h**2 / 6)) / 1e6

# Step 4: Show Results
print("\n" + "=" * 50)
print("           RESULTS")
print("=" * 50)
print(f"  Material         : {material['name']}")
print(f"  Beam Length      : {L} m")
print(f"  Applied Load     : {F} N")
print(f"  Moment of Inertia: {I:.6e} m⁴")
print(f"  Max Deflection   : {deflection_mm:.4f} mm")
print(f"  Bending Stress   : {stress:.2f} MPa")
print("=" * 50)

# Safety check
if deflection_mm < 1.0:
    print("✅ STATUS: SAFE — Deflection is within acceptable limits")
elif deflection_mm < 5.0:
    print("⚠️  STATUS: CAUTION — Deflection is moderate")
else:
    print("❌ STATUS: UNSAFE — Deflection is too high! Change material or dimensions")

print("=" * 50)