
# Manufacturing Cost and Profitability Analysis

print("MANUFACTURING COST AND PROFITABILITY ANALYSIS")

# Get input details
product_name = input("Enter product name: ")
quantity = int(input("Enter quantity produced: "))

material_cost = float(input("Enter total material cost: "))
labour_cost = float(input("Enter total labour cost: "))
machine_cost = float(input("Enter total machine cost: "))

wastage_percent = float(input("Enter wastage percentage: "))
selling_price = float(input("Enter selling price per product: "))
target_profit = float(input("Enter target profit: "))

# Validate inputs
if quantity <= 0:
    print("Quantity must be greater than zero.")

elif material_cost < 0 or labour_cost < 0 or machine_cost < 0:
    print("Costs cannot be negative.")

elif not 0 <= wastage_percent <= 100:
    print("Wastage percentage must be between 0 and 100.")

elif selling_price < 0 or target_profit < 0:
    print("Selling price and target profit cannot be negative.")

else:
    # Calculate manufacturing cost
    wastage_cost = material_cost * wastage_percent / 100

    total_cost = material_cost + labour_cost + machine_cost + wastage_cost

    cost_per_product = total_cost / quantity

    # Calculate revenue and profit
    total_revenue = selling_price * quantity

    profit = total_revenue - total_cost

    print("\n----- MANUFACTURING REPORT -----")
    print("Product Name:", product_name)
    print("Quantity Produced:", quantity)
    print("Material Cost:", material_cost)
    print("Labour Cost:", labour_cost)
    print("Machine Cost:", machine_cost)
    print("Wastage Cost:", wastage_cost)
    print("Total Manufacturing Cost:", total_cost)
    print("Cost Per Product:", round(cost_per_product, 2))
    print("Total Revenue:", total_revenue)
    print("Profit/Loss:", profit)

    # Check profitability
    if profit > 0:
        print("Status: Profit")
    elif profit < 0:
        print("Status: Loss")
    else:
        print("Status: No Profit No Loss")

    # Check target profit
    if profit >= target_profit:
        print("Target Profit Achieved!")
    else:
        print("Target Profit Not Achieved.")
