def classify_guest(total_bill):
    if total_bill >= 20000:
        return "Premium Guest"
    elif total_bill >= 15000:
        return "Gold Guest"
    elif total_bill >= 10000:
        return "Silver Guest"
    elif total_bill >= 5000:
        return "Regular Guest"
    else:
        return "Budget Guest"


def calculate_bill(guest_name, booking_id, room_type, days, charge_per_day):
    total_bill = days * charge_per_day
    category = classify_guest(total_bill)

    return {
        "guest_name": guest_name,
        "booking_id": booking_id,
        "room_type": room_type,
        "total_bill": total_bill,
        "category": category
    }


if __name__ == "__main__":
    guest_name = input("Enter guest name: ")
    booking_id = input("Enter booking ID: ")
    room_type = input("Enter room type: ")
    days = int(input("Enter number of days stayed: "))
    charge_per_day = float(input("Enter room charge per day (₹): "))

    result = calculate_bill(
        guest_name, booking_id, room_type, days, charge_per_day
    )

    print("\n--- Hotel Billing Summary ---")
    print("Guest Name:", result["guest_name"])
    print("Booking ID:", result["booking_id"])
    print("Room Type:", result["room_type"])
    print("Total Bill: ₹", result["total_bill"])
    print("Guest Category:", result["category"])
