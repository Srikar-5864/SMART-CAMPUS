def calculate_fee(tuition_fee, hostel_fee=0, transportation_fee=0):
    return tuition_fee + hostel_fee + transportation_fee


def run_fee_module():
    print("\n=== Fee Calculation System ===")

    tuition = int(input("Enter tuition fee: "))

    choice = input("Do you want hostel fee? (y/n): ")
    hostel = 0
    if choice.lower() == "y":
        hostel = int(input("Enter hostel fee: "))

    choice = input("Do you want transportation fee? (y/n): ")
    transport = 0
    if choice.lower() == "y":
        transport = int(input("Enter transportation fee: "))

    total = calculate_fee(tuition, hostel_fee=hostel, transportation_fee=transport)

    print("\n--- Fee Report ---")
    print("Tuition Fee:", tuition)
    print("Hostel Fee:", hostel)
    print("Transportation Fee:", transport)
    print("Total Fee:", total)