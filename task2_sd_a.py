import numpy as np

well_dept = np.array([56, 12, 66, 19, 32, 72, 27, 32])

# Крок 1: середнє значення
average = np.average(well_dept)            # 39.5

# Крок 2: відхилення кожного значення від середнього
deviations = well_dept - average           # [16.5 -27.5 26.5 -20.5 -7.5 32.5 -12.5 -7.5]

# Крок 3: квадрати відхилень
squared_deviations = deviations ** 2       # [272.25 756.25 702.25 420.25 56.25 1056.25 156.25 56.25]

# Крок 4: середнє значення квадратів відхилень (дисперсія)
variance = np.mean(squared_deviations)     # 434.5

# Крок 5: квадратний корінь з дисперсії = SD
sd = variance ** 0.5                       # 20.84...

print(average, deviations, squared_deviations, variance, sd, sep="\n")
print("Перевірка np.std:", np.std(well_dept))
