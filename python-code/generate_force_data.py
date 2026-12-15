
import csv
import os

from calculation import calculate_aerodynamic_forces

# PARAMETER SIMULASI
density = 1.225       # Densitas udara (kg/m^3)
diameter = 1.00       # Diameter payung (m)

# KOEFISIEN UJI SEMENTARA
# Bukan koefisien final hasil penelitian
CD = 1.0
CL = 0.5

# Membuat folder data jika belum tersedia
os.makedirs("data", exist_ok=True)

# Membuat file CSV
output_file = "data/aerodynamic_forces.csv"

with open(output_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Velocity",
        "DragForce",
        "LiftForce",
        "ResultantForce"
    ])

    # Variasi kecepatan angin 2–20 m/s
    for velocity in range(2, 21):

        result = calculate_aerodynamic_forces(
            velocity,
            diameter,
            CD,
            CL,
            density
        )

        writer.writerow([
            velocity,
            result["drag_force"],
            result["lift_force"],
            result["resultant_force"]
        ])

print("Data gaya aerodinamika berhasil dibuat!")
print("Lokasi file:", os.path.abspath(output_file))
