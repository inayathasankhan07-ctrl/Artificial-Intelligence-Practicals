# Confidence Factor System

rules = {
    "Fever": 0.8,
    "Cough": 0.7,
    "Headache": 0.6
}

print("Confidence Factors:")
for symptom, cf in rules.items():
    print(symptom, ":", cf)

# Calculate combined confidence factor
cf1 = rules["Fever"]
cf2 = rules["Cough"]

combined_cf = cf1 + cf2 * (1 - cf1)

print("\nCombined Confidence Factor:", combined_cf)

if combined_cf >= 0.7:
    print("Conclusion: High confidence in the outcome")
else:
    print("Conclusion: Low confidence in the outcome")
