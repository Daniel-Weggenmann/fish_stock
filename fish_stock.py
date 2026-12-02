"""
Fish stock in a lake with a fixed catch quota.

Every year the stock grows by a fixed rate.
Then the fishing boats take a fixed number of fish (the catch quota):

    stock = stock + growth_rate * stock - catch_quota
"""

# Parameters of the model
stock = 1000         # number of fish at the start
growth_rate = 0.1    # the stock grows by 10 % per year
catch_quota = 120    # number of fish caught per year
years = 10           # number of years to simulate

print(f"Start: {stock} fish")

for year in range(1, years + 1):
    stock = stock + growth_rate * stock - catch_quota

    # There cannot be fewer than 0 fish: the lake is empty
    if stock < 0:
        stock = 0

    print(f"Year {year}: {stock:.0f} fish")

if stock == 0:
    print("The stock has collapsed.")
else:
    print(f"After {years} years there are {stock:.0f} fish left.")
