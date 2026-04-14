import math

# -----------------------------------------
# Rotating Spaceship Artificial Gravity Demo
# -----------------------------------------

g_earth = 9.81  # m/s^2

# You can change this if your spaceship radius is different
RADIUS = 24.84  # meters

# Default astronaut speeds for each action
JUMP_SPEED = 2.0        # m/s, inward/outward relative motion
RUN_SPEED = 4.5         # m/s, tangential running speed


def rpm_to_omega(rpm):
    """
    Convert revolutions per minute to angular velocity in rad/s.
    """
    return rpm * 2 * math.pi / 60


def artificial_gravity(omega, r):
    """
    Centripetal acceleration magnitude: a = omega^2 * r
    """
    return omega**2 * r


def gravity_percent_of_earth(a):
    """
    Convert acceleration to percent of Earth's gravity.
    """
    return (a / g_earth) * 100


def coriolis_acceleration(omega, v_relative):
    """
    Magnitude of Coriolis acceleration: a_c = 2 * omega * v
    """
    return 2 * omega * abs(v_relative)


def get_location_gravity(omega, radius):
    """
    Ask where the astronaut is located and return the radius and gravity there.
    """
    print("\n--- Astronaut Location Menu ---")
    print("1. Center")
    print("2. Hallway")
    print("3. Rim")

    location_choice = input("Choose a location (1, 2, or 3): ").strip()

    if location_choice == "1":
        location_name = "Center"
        location_r = 0
    elif location_choice == "2":
        location_name = "Hallway"
        location_r = radius / 2
    elif location_choice == "3":
        location_name = "Rim"
        location_r = radius
    else:
        print("Invalid location choice. Please run the program again.")
        return None, None, None

    location_gravity = artificial_gravity(omega, location_r)

    print(f"\nAstronaut location: {location_name}")
    print(f"Distance from center: {location_r:.1f} m")
    print(f"Gravity at this location: {location_gravity:.3f} m/s^2 ({gravity_percent_of_earth(location_gravity):.1f}% of Earth gravity)")

    return location_name, location_r, location_gravity


def print_gravity_report(omega, radius):
    """
    Print gravity at center, halfway down hallway, and rim.
    """
    center_r = 0
    hallway_r = radius / 2
    rim_r = radius

    a_center = artificial_gravity(omega, center_r)
    a_hallway = artificial_gravity(omega, hallway_r)
    a_rim = artificial_gravity(omega, rim_r)

    print("\n--- Artificial Gravity Report ---")
    print(f"Ship radius: {radius:.1f} m")
    print(f"Angular velocity: {omega:.4f} rad/s")

    print(f"\nAt the center (r = 0 m):")
    print(f"  Gravity = {a_center:.3f} m/s^2 ({gravity_percent_of_earth(a_center):.1f}% of Earth gravity)")

    print(f"\nAt the hallway (r = {hallway_r:.1f} m):")
    print(f"  Gravity = {a_hallway:.3f} m/s^2 ({gravity_percent_of_earth(a_hallway):.1f}% of Earth gravity)")

    print(f"\nAt the rim (r = {rim_r:.1f} m):")
    print(f"  Gravity = {a_rim:.3f} m/s^2 ({gravity_percent_of_earth(a_rim):.1f}% of Earth gravity)")


def astronaut_action(omega, location_name, location_gravity):
    """
    Ask what the astronaut does and calculate Coriolis acceleration
    and effective felt gravity at the chosen location.
    """
    print("\n--- Astronaut Action Menu ---")
    print("1. Jump")
    print("2. Run opposite the rotation")
    print("3. Run with the rotation")

    choice = input("Choose an action (1, 2, or 3): ").strip()

    if choice == "1":
        v = JUMP_SPEED
        a_c = coriolis_acceleration(omega, v)

        print(f"\nAstronaut action: Jump")
        print(f"Location: {location_name}")
        print(f"Jump speed used: {v:.2f} m/s")
        print(f"Coriolis acceleration: {a_c:.3f} m/s^2")

        print("\nExplanation:")
        print("  When the astronaut jumps, they are no longer fully carried by the rotating floor.")
        print("  From their point of view, their path appears to curve because of the Coriolis effect.")
        print("  They would drift sideways relative to the floor.")

        print(f"\nGravity at this location before leaving the floor: {location_gravity:.3f} m/s^2")
        print("Once airborne, they can feel temporary apparent weightlessness relative to the floor.")

    elif choice == "2":
        v = RUN_SPEED
        a_c = coriolis_acceleration(omega, v)
        effective_gravity = max(location_gravity - a_c, 0)

        print(f"\nAstronaut action: Run opposite the rotation")
        print(f"Location: {location_name}")
        print(f"Running speed used: {v:.2f} m/s")
        print(f"Coriolis acceleration: {a_c:.3f} m/s^2")
        print(f"Effective felt gravity: {effective_gravity:.3f} m/s^2 ({gravity_percent_of_earth(effective_gravity):.1f}% of Earth gravity)")

        print("\nExplanation:")
        print("  Running opposite the rotation reduces the force they feel from the floor.")
        print("  They may feel lighter for a short time.")
        print("  If this reduction is large enough, they may briefly feel almost weightless.")
        print("  They would not float forever; they would eventually settle back into the rotating motion.")

    elif choice == "3":
        v = RUN_SPEED
        a_c = coriolis_acceleration(omega, v)
        effective_gravity = location_gravity + a_c

        print(f"\nAstronaut action: Run with the rotation")
        print(f"Location: {location_name}")
        print(f"Running speed used: {v:.2f} m/s")
        print(f"Coriolis acceleration: {a_c:.3f} m/s^2")
        print(f"Effective felt gravity: {effective_gravity:.3f} m/s^2 ({gravity_percent_of_earth(effective_gravity):.1f}% of Earth gravity)")

        print("\nExplanation:")
        print("  Running with the rotation increases the force they feel from the floor.")
        print("  They would feel heavier than before.")

    else:
        print("Invalid choice. Please run the program again and choose 1, 2, or 3.")


def main():
    print("=== Rotating Spaceship Artificial Gravity Simulator ===")
    print("Choose an RPM:")
    print("1. 6 RPM")
    print("2. 9 RPM")
    print("3. 12 RPM")

    rpm_choice = input("Enter 1, 2, or 3: ").strip()

    if rpm_choice == "1":
        rpm = 6
    elif rpm_choice == "2":
        rpm = 9
    elif rpm_choice == "3":
        rpm = 12
    else:
        print("Invalid RPM choice. Please run the program again.")
        return

    omega = rpm_to_omega(rpm)

    print(f"\nYou selected {rpm} RPM.")
    print_gravity_report(omega, RADIUS)

    location_name, location_r, location_gravity = get_location_gravity(omega, RADIUS)

    if location_name is None:
        return

    astronaut_action(omega, location_name, location_gravity)


if __name__ == "__main__":
    main()
