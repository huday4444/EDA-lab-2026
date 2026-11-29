import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("MOSFET_ID_VDS.csv")
vgs_values = df['V_GS (V)'].unique()
plt.figure(figsize=(8,6))
gd_dict = {}

for i in vgs_values:
    subset = df[df['V_GS (V)'] == i].sort_values('V_DS (V)')
    vds = subset['V_DS (V)'].values
    id_ma = subset['I_D (mA)'].values

    gd = np.gradient(id_ma, vds)
    gd_dict[i] = {'vds': vds, 'gd': gd}
    
    # Plot the conductance curve
    plt.plot(vds, gd, label=f'$V_{{GS}}$ = {i} V', linewidth=2,marker="o")

# 3. Formatting the plot
plt.title("Drain Conductance ($g_d$) vs $V_{DS}$")
plt.xlabel("$V_{DS}$ (V)")
plt.ylabel("$g_d$ (mS)")
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(title="Gate Voltage")
plt.savefig("gd_plot.png", dpi=300, bbox_inches='tight')
plt.show()

# 4. Extract r_o at the highest V_GS in saturation
max_vgs = vgs_values.max()
# Pull the last g_d value (at max V_DS = 5.0V) for the max V_GS curve
gd_sat = gd_dict[max_vgs]['gd'][-1] 

# Calculate r_o (1 / mS = kOhms)
r_o_kohm = 1 / gd_sat
print(f"Calculated r_o at V_GS = {max_vgs}V (Saturation): {r_o_kohm:.3f} kOhms")