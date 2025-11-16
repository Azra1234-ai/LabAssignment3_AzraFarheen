# TGNPDCL Electricity Bill Generator

def calculate_bill():
    """Calculate TGNPDCL electricity bill based on customer details"""
    
    # Read inputs
    pu = float(input("Enter Previous Unit (PU): "))
    cu = float(input("Enter Current Unit (CU): "))
    customer_type = input("Enter Customer Type (Domestic/Commercial/Industrial): ").lower()
    
    # Calculate Energy Consumed (EC)
    ec = cu - pu
    
    # Determine rates based on customer type
    if customer_type == "domestic":
        rate_per_unit = 5.0
        fixed_charge = 50
        consumption_charge = 2.0
    elif customer_type == "commercial":
        rate_per_unit = 8.0
        fixed_charge = 100
        consumption_charge = 3.0
    elif customer_type == "industrial":
        rate_per_unit = 6.5
        fixed_charge = 150
        consumption_charge = 2.5
    else:
        print("Invalid customer type")
        return
    
    # Calculate charges
    fc = fixed_charge  # Fixed Charge
    cc = ec * rate_per_unit  # Consumption Charge
    ed = cc * 0.10  # Education Cess/Duty (10% of consumption charge)
    
    # Calculate total bill
    total_bill = fc + cc + ed
    
    # Print bill details
    print("\n" + "="*40)
    print("TGNPDCL ELECTRICITY BILL")
    print("="*40)
    print(f"Previous Unit (PU): {pu:.2f}")
    print(f"Current Unit (CU): {cu:.2f}")
    print(f"Energy Consumed (EC): {ec:.2f} units")
    print(f"Customer Type: {customer_type.capitalize()}")
    print("-"*40)
    print(f"Fixed Charge (FC): ₹{fc:.2f}")
    print(f"Consumption Charge (CC): ₹{cc:.2f}")
    print(f"Education Duty (ED): ₹{ed:.2f}")
    print("-"*40)
    print(f"TOTAL BILL: ₹{total_bill:.2f}")
    print("="*40)

if __name__ == "__main__":
    calculate_bill()