# Rule-Based Legal Eligibility Checker

age = int(input("Enter your age: "))

print("\nEligibility Results:")

# Voting eligibility
if age >= 18:
    print("Voting: Eligible")
else:
    print("Voting: Not Eligible")

# Driving eligibility
if age >= 18:
    print("Driving (Private Vehicle): Age eligible")
else:
    print("Driving (Private Vehicle): Not eligible")

# Employment eligibility
if age >= 14:
    print("Employment: May be eligible for legally permitted work")
else:
    print("Employment: Not eligible for employment")

