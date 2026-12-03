# Electrical Engineering Tool: Two-Wire Cable Voltage Drop & Sizing Calculator
# Standard reference: Maximum allowable voltage drop for branch circuits is 3.0%


def get_resistivity(material: str) -> float:
    """Return electrical resistivity in (Ohm * mm^2 / m) at 20 degrees Celsius."""
    # Standard resistivity values at 20 °C reference temperature
    resistivity_table = {
        "copper": 0.0175,
        "aluminum": 0.0282,
    }
    return resistivity_table[material]


def validate_inputs(
    source_voltage: float,
    load_current: float,
    cable_length: float,
    cross_section_area: float,
    material: str,
) -> None:
    """Validate that all engineering inputs are positive and within realistic bounds."""
    if material not in ("copper", "aluminum"):
        raise ValueError("Invalid conductor material. Choose 'copper' or 'aluminum'.")

    # Reject zero or negative values (physically invalid)
    if source_voltage <= 0 or load_current <= 0 or cable_length <= 0 or cross_section_area <= 0:
        raise ValueError("All numeric values must be strictly greater than zero.")

    # Reject out-of-bounds values for low-voltage distribution cables
    if source_voltage > 1000:
        raise ValueError("Source voltage is out of bounds (must not exceed 1000 V).")
    if load_current > 2000:
        raise ValueError("Load current is out of bounds (must not exceed 2000 A).")
    if cable_length > 5000:
        raise ValueError("Cable length is out of bounds (must not exceed 5000 m).")
    if cross_section_area > 1000:
        raise ValueError("Cable cross-section area is out of bounds (must not exceed 1000 mm^2).")


def calculate_loop_resistance(
    resistivity: float, cable_length: float, cross_section_area: float
) -> float:
    """Calculate total two-wire (go-and-return) cable resistance in Ohms."""
    # Factor of 2 accounts for both phase (go) and neutral (return) conductors
    return (2 * resistivity * cable_length) / cross_section_area


def calculate_voltage_drop(
    load_current: float, resistance: float, source_voltage: float
) -> tuple[float, float, float, float]:
    """Compute voltage drop (V), drop percentage (%), load voltage (V), and power loss (W)."""
    voltage_drop = load_current * resistance
    drop_percentage = (voltage_drop / source_voltage) * 100
    load_voltage = source_voltage - voltage_drop
    power_loss = (load_current ** 2) * resistance
    return voltage_drop, drop_percentage, load_voltage, power_loss


def evaluate_cable_suitability(drop_percentage: float, max_limit: float = 3.0) -> str:
    """Check whether the voltage drop satisfies the 3.0% engineering limit."""
    if drop_percentage <= max_limit:
        return "ACCEPTABLE (Within the 3.0% standard limit)"
    return "REJECTED (Exceeds 3.0% limit - choose a larger cable cross-section)"


def main() -> None:
    print("=== Cable Voltage Drop & Sizing Calculator (Electrical Engineering) ===")
    try:
        material = input("Enter conductor material (copper / aluminum): ").strip().lower()
        source_voltage = float(input("Enter source voltage (V): "))
        load_current = float(input("Enter load current (A): "))
        cable_length = float(input("Enter one-way cable length (m): "))
        cross_section_area = float(input("Enter cable cross-section area (mm^2): "))

        validate_inputs(
            source_voltage, load_current, cable_length, cross_section_area, material
        )

        resistivity = get_resistivity(material)
        resistance = calculate_loop_resistance(
            resistivity, cable_length, cross_section_area
        )
        voltage_drop, drop_percentage, load_voltage, power_loss = calculate_voltage_drop(
            load_current, resistance, source_voltage
        )
        decision = evaluate_cable_suitability(drop_percentage)

        print("\n--- Calculation Results ---")
        print(f"Total Cable Resistance : {resistance:.4f} Ohm")
        print(f"Voltage Drop           : {voltage_drop:.2f} V")
        print(f"Voltage Drop Percent   : {drop_percentage:.2f} %")
        print(f"Voltage at Load        : {load_voltage:.2f} V")
        print(f"Cable Power Loss       : {power_loss:.2f} W")
        print(f"Engineering Decision   : {decision}")

    except ValueError as error:
        print(f"\n[Input Error]: {error}")


if __name__ == "__main__":
    main()
