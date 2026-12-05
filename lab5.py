passengers_age = 25
ticket_confirmed = True

if passengers_age>=18 and ticket_confirmed:
    print("Passenger eligible for Traveling")

confirmed_seat = True
rac_seat = True

if confirmed_seat or rac_seat:
    print("Reservation Available.")

ticket_cancelled = False

if not ticket_cancelled:
    print("Ticket is Active")

passengers_age = 65
payment_completed = True

if passengers_age >= 60 and payment_completed:
    print("Senior Citizen Reservation Approved.")

available_seats = 5
payment_status = True

if available_seats > 0 and payment_status:
    print("Ticket Confirmed Succesfully.")
else:
    print("Reservation Failed.")


valid_id_proof = True
booking_time_valid = True

if valid_id_proof and booking_time_valid:
    print("Tatkaal Booking Allowed.")
else:
    print("Tatkall Booking Denied.")

passenger_name = "Rahul Sharma"
passengers_age = 30
available_seats = 2
payment_completed = True
ticket_cancelled = False

if (passengers_age>=18 and available_seats > 0 and payment_completed and not ticket_cancelled):
    print("===================================")
    print(" Indian Railways Reservation ")
    print("===================================")
    print("Passenger Name :", passenger_name)
    print("Reservation Status : Confirmed")
else:
    print("Reservation Failed")
    
