# Car Fault Diagnosis Expert System

print("Answer with yes or no")

battery = input("Is the battery weak? ").lower()
starting = input("Is the engine failing to start? ").lower()
fuel = input("Is there sufficient fuel? ").lower()
sound = input("Is there a clicking sound? ").lower()

if battery == "yes" and sound == "yes":
    print("Diagnosis: Weak or discharged battery")

elif starting == "yes" and fuel == "no":
    print("Diagnosis: Fuel shortage")

elif starting == "yes" and battery == "no" and fuel == "yes":
    print("Diagnosis: Possible starter or ignition problem")

else:
    print("Diagnosis: No specific fault identified")