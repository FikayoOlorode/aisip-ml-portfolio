'''Country & Capital Lookup'''
# Dictionary of 10 African countries and their capitals
african_capitals = {
    "Nigeria": "Abuja",
    "Ghana": "Accra",
    "Kenya": "Nairobi",
    "South Africa": "Pretoria",
    "Egypt": "Cairo",
    "Morocco": "Rabat",
    "Senegal": "Dakar",
    "Ethiopia": "Addis Ababa",
    "Tanzania": "Dodoma",
    "Rwanda": "Kigali"
}

# Simulating user input
search_country = "Rwanda" 

# Dictionary lookup using .get() to handle missing entries gracefully
capital = african_capitals.get(search_country)

if capital:
    print(f"The capital of {search_country} is {capital}.")
else:
    print(f"Sorry, {search_country} is not in our database.")
