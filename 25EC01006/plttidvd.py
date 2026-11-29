import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the actual CSV file
df = pd.read_csv("MOSFET_ID_VDS.csv")

# 2. Extract the unique Gate Voltages (V_GS) to loop through
vgs_values = df['V_GS (V)'].unique()

# 3. Set up the figure size
plt.figure(figsize=(8, 6))

# 4. Loop through each V_GS value and plot its V_DS vs I_D curve
for vgs in vgs_values:
    # Filter the dataframe for the current gate voltage
    subset = df[df['V_GS (V)'] == vgs]
    
    # Plot the curve
    plt.plot(subset['V_DS (V)'], subset['I_D (mA)'], label=f'$V_{{GS}}$ = {vgs} V', linewidth=2)

# 5. Add all the required labels, title, and grid
plt.title("MOSFET Output Characteristics ($I_D - V_{DS}$)")
plt.xlabel("$V_{DS}$ (V)")
plt.ylabel("$I_D$ (mA)")
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(title="Gate Voltage")

# 6. Save as a 300 dpi PNG and show the plot
plt.savefig("output_characteristics.png", dpi=300, bbox_inches='tight')
plt.show()