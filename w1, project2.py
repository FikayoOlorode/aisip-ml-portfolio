'''GDP per Capita Categorizer '''
country = "Senegal"
gdp_per_capita = 1600 # GDP per capita in USD

print(f"Analyzing economy for: {country}")

# Categorization using if/elif/else
if gdp_per_capita < 1135:
    category = "Low Income"
elif gdp_per_capita <= 13845:
    category = "Middle Income"
else:
    category = "High Income"

print(f"With a GDP per capita of ${gdp_per_capita}, {country} is categorized as: {category}.")
