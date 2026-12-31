# Task 5: Scenario Testing and Strategy Evaluation
# Hospital Delivery Robot

def test_scenario(name, distance, speed, energy, obstacle=False, urgent=False):

    print("\nScenario:", name)

    if obstacle:
        print("Unexpected obstacle detected!")
        print("Robot stops and selects an alternate route.")

    if urgent:
        print("Urgent delivery request received!")
        print("Robot gives priority to emergency delivery.")

    time = distance / speed

    print("Route Distance:", distance, "meters")
    print("Delivery Time:", round(time, 2), "minutes")
    print("Energy Used:", energy, "units")
    print("Collision: No")

    if obstacle:
        print("Result: Delivery completed using alternate route.")
    elif urgent:
        print("Result: Emergency delivery completed first.")
    else:
        print("Result: Normal delivery completed.")


print("HOSPITAL DELIVERY ROBOT - TESTING")

# Test Case 1: Normal Operation
test_scenario(
    "Normal Operation",
    120, 30, 8
)

# Test Case 2: Unexpected Obstacle
test_scenario(
    "Unexpected Obstacle",
    155, 30, 10,
    obstacle=True
)

# Test Case 3: Urgent Delivery
test_scenario(
    "Urgent Delivery",
    135, 30, 9,
    urgent=True
)
