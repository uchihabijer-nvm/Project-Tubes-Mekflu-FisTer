
import math


def dynamic_pressure(velocity, density=1.225):
    """
    Menghitung tekanan dinamis udara.

    Parameters:
        velocity : kecepatan angin (m/s)
        density  : densitas udara (kg/m^3)

    Returns:
        Tekanan dinamis (Pa)
    """
    if velocity < 0:
        raise ValueError("Kecepatan angin tidak boleh negatif.")

    if density <= 0:
        raise ValueError("Densitas udara harus positif.")

    return 0.5 * density * velocity**2


def pressure_distribution(velocity, pressure_coefficient, density=1.225):
    """
    Menghitung tekanan relatif terhadap tekanan referensi.

    pressure_coefficient adalah koefisien tekanan Cp.
    """
    q = dynamic_pressure(velocity, density)
    return pressure_coefficient * q


def calculate_aerodynamic_forces(
    velocity,
    diameter,
    drag_coefficient,
    lift_coefficient,
    density=1.225
):
    """
    Menghitung gaya drag dan lift berdasarkan
    konvensi koefisien D^2.

    Returns:
        Gaya drag (N)
        Gaya lift (N)
        Gaya resultan (N)
    """
    if diameter <= 0:
        raise ValueError("Diameter payung harus positif.")

    q = dynamic_pressure(velocity, density)

    reference_area = diameter**2

    drag = q * reference_area * drag_coefficient
    lift = q * reference_area * lift_coefficient

    resultant = math.sqrt(drag**2 + lift**2)

    return {
        "dynamic_pressure": q,
        "drag_force": drag,
        "lift_force": lift,
        "resultant_force": resultant
    }


if __name__ == "__main__":
    # Parameter dasar model payung
    velocity = 8.0
    diameter = 1.0
    density = 1.225

    # Koefisien sementara untuk pengujian fungsi.
    # BUKAN koefisien hasil penelitian Nomura.
    cd_test = 1.0
    cl_test = 0.5

    results = calculate_aerodynamic_forces(
        velocity,
        diameter,
        cd_test,
        cl_test,
        density
    )

    print("=== UJI PERHITUNGAN PAYUNG ===")
    print(f"Kecepatan angin : {velocity:.2f} m/s")
    print(f"Diameter payung : {diameter:.2f} m")
    print(f"Tekanan dinamis : {results['dynamic_pressure']:.2f} Pa")
    print(f"Gaya drag       : {results['drag_force']:.2f} N")
    print(f"Gaya lift       : {results['lift_force']:.2f} N")
    print(f"Gaya resultan   : {results['resultant_force']:.2f} N")
