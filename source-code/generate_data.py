
print("PROGRAM GENERATE DATA DIMULAI")

import csv
import os
from calculation import dynamic_pressure

density = 1.225

os.makedirs("data", exist_ok=True)

with open("data/dynamic_pressure.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Velocity", "DynamicPressure"])

    for velocity in range(2, 21):
        pressure = dynamic_pressure(velocity, density)
        writer.writerow([velocity, pressure])

print("Data simulasi berhasil dibuat!")
print("Lokasi file:", os.path.abspath("data/dynamic_pressure.csv"))
