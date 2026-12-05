# Bayes' Theorem

# Probability of having a disease
P_D = 0.01

# Probability of testing positive if diseased
P_T_D = 0.95

# Probability of testing positive if healthy
P_T_H = 0.05

# Probability of being healthy
P_H = 1 - P_D

# Total probability of positive test
P_T = (P_T_D * P_D) + (P_T_H * P_H)

# Posterior probability
P_D_T = (P_T_D * P_D) / P_T

print("Probability of positive test:", P_T)
print("Probability of disease given positive test:", P_D_T)
print("Percentage:", P_D_T * 100, "%")

