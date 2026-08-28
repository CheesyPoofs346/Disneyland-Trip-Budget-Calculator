# Name: Dylan
# Period: PM
# Disneyland Trip Budget Calculator

print("Welcome to the Disneyland Trip Budget Calculator!")
print()
print("Let's plan your Disneyland road trip.")
print("I'll ask you some questions and estimate how much everything will cost!")
print()

# trip info questions
name = input("What is your name? ")
people = int(input("How many people are going? "))
days = int(input("How many Disneyland park days? "))
hotel_nights = int(input("How many hotel nights? "))
print()

# ticket, food, and souvenir questions
park_hopper = float(input("What is the Park Hopper ticket price? "))
spent = int(input("How much will one person spend on food each day? "))
souvenirs = int(input("How much will one person spend on souvenirs? "))
print()

# hotel questions
hotel_price = int(input("How much is one hotel room per night? "))
hotel_rooms = int(input("How many hotel rooms do you need? "))
print()

# gas and parking questions
distance = int(input("How many miles away is Disneyland? "))
mpg = float(input("What is your vehicle's MPG? "))
gas_price = float(input("What is today's gas price? "))
parking = int(input("How much is Disneyland parking per day? "))
print()

# how much they wanna spend total
budget = int(input("What is your total trip budget? "))
print()
print("--------- DISNEYLAND TRIP REPORT ---------")
print()

# travelers, people, and park days
print("Travelers: " + str(name))
print("People Going: " + str(people))
print("Park Days: " + str(days))
print()

# ticket, food, and souvenir calculations
print("Total Park Hopper Cost: " + str(park_hopper) + " x " + str(people) + " people = $" + f"{park_hopper * people:,.2f}")
print("Total Food Cost: $" + f"{spent * people * days:,.2f}")
print("Total Souvenir Cost: $" + f"{souvenirs * people:,.2f}")
print("Total Hotel Cost: $" + f"{hotel_price * hotel_rooms * hotel_nights:,.2f}")
print()

# gas and parking calculations
print("Round-Trip Distance: " + str(distance * 2) + " miles")
print("Gallons Needed: " + f"{(distance * 2) / mpg:,.2f}" + " gallons")
print("Gas Cost: $" + f"{((distance * 2) / mpg) * gas_price:,.2f}")
print("Parking: $" + f"{parking * days:,.2f}")
print()

# add everything up and print final cost
print("Final Trip Cost: $" + f"{park_hopper * people + (spent * people * days) + (souvenirs * people) + (hotel_price * hotel_rooms * hotel_nights) + (((distance * 2) / mpg) * gas_price) + (parking * days):,.2f}")
print() 

# split the total between people and between days
print("Cost Per Person: $" + f"{(park_hopper * people + (spent * people * days) + (souvenirs * people) + (hotel_price * hotel_rooms * hotel_nights) + (((distance * 2) / mpg) * gas_price) + (parking * days)) / people:,.2f}")
print("Cost Per Park Day: $" + f"{(park_hopper * people + (spent * people * days) + (souvenirs * people) + (hotel_price * hotel_rooms * hotel_nights) + (((distance * 2) / mpg) * gas_price) + (parking * days)) / days:,.2f}")
print()

# say if they are over or under what they wanted to spend
print("Trip Budget: $" + f"{budget:,.2f}")
print("Budget Difference: $" + f"{budget - (park_hopper * people + (spent * people * days) + (souvenirs * people) + (hotel_price * hotel_rooms * hotel_nights) + (((distance * 2) / mpg) * gas_price) + (parking * days)):,.2f}")
print()

# goodbye message
print("Thanks for using the Disneyland Trip Budget Calculator!")
print("Have a magical trip!")