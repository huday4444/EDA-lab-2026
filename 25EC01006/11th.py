import pandas as pd
import matplotlib.pyplot as plt

# 1. Define your filename here (change this to the exact name of your downloaded file)
file_name = "Diode_IV_Temperature.csv"

# Load the data
df = pd.read_csv(file_name)

# 2. Update these strings to match the EXACT column names in your CSV.
# You can run print(df.columns) to see what they are called.
temp_col = 'T (C)'  # or 'Temp', 'T (C)', etc.
v_col = 'V (V)'         # or 'V_D', 'V (V)'
i_col = 'I (mA)'        # or 'I_D', 'I (mA)'

# Get the unique temperature values to loop through
temperatures = df[temp_col].unique()

# 3. Set up the figure
plt.figure(figsize=(8, 6))

# 4. Loop through each temperature and plot the corresponding I-V curve
for temp in temperatures:
    # Filter the dataframe for the current temperature
    subset = df[df[temp_col] == temp]
    
    # Plot the curve
    plt.plot(subset[v_col], subset[i_col], label=f'{temp}', linewidth=2)

# 5. Add all the required labels, title, legend, and grid
plt.title("Diode I-V Characteristics across Temperatures")
plt.xlabel("Voltage (V)")
plt.ylabel("Current (mA)")
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(title="Temperature")

# 6. Save as a PNG at exactly 350 dpi as requested
plt.savefig("diode_iv_curves.png", dpi=350, bbox_inches='tight')

# Display the plot
plt.show()
print("Plot saved successfully as diode_iv_curves.png")