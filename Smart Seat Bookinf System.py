# Smart Library Seat Booking System

seats = {i: None for i in range(1, 11)}  # 10 seats

def show_seats():
    print("\nSeat Status:")
    for seat, name in seats.items():
        if name:
            print(f"Seat {seat}: Booked by {name}")
        else:
            print(f"Seat {seat}: Available")

def book_seat():
    name = input("Enter your name: ")
    seat_no = int(input("Enter seat number (1-10): "))
    
    if seats[seat_no] is None:
        seats[seat_no] = name
        print("✅ Seat booked successfully!")
    else:
        print("❌ Seat already booked!")

def cancel_booking():
    seat_no = int(input("Enter seat number to cancel: "))
    
    if seats[seat_no]:
        seats[seat_no] = None
        print("✅ Booking cancelled!")
    else:
        print("❌ Seat is already empty!")

def main():
    while True:
        print("\n--- Library Menu ---")
        print("1. Show Seats")
        print("2. Book Seat")
        print("3. Cancel Booking")
        print("4. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            show_seats()
        elif choice == "2":
            book_seat()
        elif choice == "3":
            cancel_booking()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

main()