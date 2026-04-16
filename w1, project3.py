'''Largest City Finder'''
# List of tuples: (City, Country, Population in millions)
african_cities = [
    ("Lagos", "Nigeria", 15.3),
    ("Cairo", "Egypt", 10.0),
    ("Kinshasa", "DRC", 11.8),
    ("Nairobi", "Kenya", 4.3),
    ("Johannesburg", "South Africa", 5.6),
    ("Addis Ababa", "Ethiopia", 3.8)
]

# Sort the list based on population (index 2 of each tuple) in descending order
african_cities.sort(key=lambda x: x[2], reverse=True)

print("Top 3 Most Populated Cities in the List:")

# For loop to process and print the top 3
for i in range(3):
    city = african_cities[i][0]
    country = african_cities[i][1]
    population = african_cities[i][2]
    print(f"{i + 1}. {city}, {country} - {population} million")
