#  ticket_management_system

passenger_name = "Rahul Mohite"
passenger_age = 24
gender = "Male"
mobile_number = 9270056787

print("Passenger Name :", passenger_name)
print("Passenger Age  :", passenger_age)
print("Gender         :", gender)
print("Mobile Number  :", mobile_number)

train_name = "Shirwal Express"
seat_number  = "B2-45"
ticket_price = 2450
journey_date = "25-may-2026"

print("Train Name   :", train_name)
print("Seat Number  :", seat_number)
print("Ticket Price :", ticket_price)
print("Journey Date :", journey_date)

number_of_passengers = 3
ticket_price = 2450

total_fare = ticket_price*number_of_passengers
print("Total Fare: ",total_fare)

gst_percentage = 5

gst_amount = (total_fare*gst_percentage)/100
print("GST Amount: ",gst_amount)

final_amount = total_fare + gst_amount
print("Final Amount: ",final_amount)

print("----------- Indian Railways Ticket -----------")
print("Passenger Name :", passenger_name)
print("Train Name 	  :", train_name)
print("Seat Number	  :", seat_number)
print("Journey Date   :", journey_date)
print("Passengers 	  :", number_of_passengers)
print("Ticket Fare	  :", total_fare)
print("GST Amount 	  :", gst_amount)
print("Final Amount   :", final_amount)
print("----------------------------------------------")