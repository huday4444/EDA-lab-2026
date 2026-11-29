import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("MOSFET_ID_VDS.csv")
vds_target = 0.5 
df_linear = df[df['V_DS (V)'] == vds_target]

vgs = df_linear['V_GS (V)'].values
id_lin = df_linear['I_D (mA)'].values

m, c = np.polyfit(vgs, id_lin, 1)
vt_estimate = -c / m

plt.figure(figsize=(8, 6))
plt.plot(vgs, id_lin, 'o', label="Simulated Data", markersize=8)

vgs_fit = np.linspace(1.5, 5.0, 100)
id_fit = m * vgs_fit + c
plt.plot(vgs_fit, id_fit, '--', label=f"Linear Fit ($V_T$ = {vt_estimate:.2f} V)", color='red')

plt.axhline(0, color='black', linewidth=1)
plt.axvline(vt_estimate, color='gray', linestyle=':', label="x-intercept ($V_T$)")

plt.title(f"$V_T$ Extraction via Linear Extrapolation ($V_{{DS}}$ = {vds_target} V)")
plt.xlabel("$V_{GS}$ (V)")
plt.ylabel("$I_D$ (mA)")
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.savefig("vt_extrapolation.png", dpi=300, bbox_inches='tight')
print(f"V_T: {vt_estimate}")