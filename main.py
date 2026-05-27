import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt
from datetime import datetime

# --- Step 1: Load bug CSV ---
df = pd.read_csv("eclipse_bugs.csv")

# Ensure report_date is datetime
df['Changed'] = pd.to_datetime(df['Changed'])

# --- Step 2: Convert to time intervals since first bug ---
df = df.sort_values(by='Changed')
first_date = df['Changed'].min()
df['t_days'] = (df['Changed'] - first_date).dt.days

# --- Step 3: Compute cumulative failures ---
df['cum_failures'] = np.arange(1, len(df)+1)

t = df['t_days'].values
cum_fail = df['cum_failures'].values

# --- Step 4: Yamada S-Shaped model ---
def yamada_s_shaped(t, a, b):
    return a * (1 - (1 + b*t)*np.exp(-b*t))

# --- Step 5: Fit model ---
params, _ = curve_fit(yamada_s_shaped, t, cum_fail, maxfev=10000)
a, b = params

print(f"Estimated total bugs (a): {a:.2f}")
print(f"Fault detection rate (b): {b:.5f}")

# Remaining faults estimate
remaining = a - cum_fail[-1]
print(f"Remaining faults estimate: {remaining:.2f}")

# --- Step 6: Plot ---
plt.figure(figsize=(10,6))
plt.scatter(t, cum_fail, label="Actual cumulative failures", color='blue')
t_line = np.linspace(0, t.max(), 200)
plt.plot(t_line, yamada_s_shaped(t_line, a, b),
         label="Yamada S-Shaped model", color='red')
plt.xlabel("Time (days since first bug)")
plt.ylabel("Cumulative failures")
plt.title("Software Reliability Growth – Eclipse Bug Data")
plt.legend()
plt.grid(True)
plt.show()
