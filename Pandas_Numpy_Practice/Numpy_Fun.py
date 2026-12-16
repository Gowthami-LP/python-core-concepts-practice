import numpy as np

salaries = np.array([25000, 30000, 35000, 40000, 50000])

print("Total:", np.sum(salaries))
print("Average:", np.mean(salaries))
print("Maximum:", np.max(salaries))
print("Minimum:", np.min(salaries))
print("Median:", np.median(salaries))
print("Standard Deviation:", np.std(salaries))
print("Sorted:", np.sort(salaries))