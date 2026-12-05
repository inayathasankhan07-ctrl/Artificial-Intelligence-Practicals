# Bayesian Network using probability tables
P_B = 0.001
P_E = 0.002

# P(Alarm | Burglary, Earthquake)
P_A_BE = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001
}

# Joint probability of Burglary, Earthquake and Alarm
joint = P_B * P_E * P_A_BE[(True, True)]

print("Joint Probability P(B,E,A):", joint)

# Calculate P(Burglary | Alarm)
numerator = 0
denominator = 0

for b in [True, False]:
    for e in [True, False]:

        pb = P_B if b else 1 - P_B
        pe = P_E if e else 1 - P_E

        pa = P_A_BE[(b, e)]

        probability = pb * pe * pa

        denominator += probability

        if b:
            numerator += probability

posterior = numerator / denominator

print("P(Alarm):", denominator)
print("P(Burglary | Alarm):", posterior)