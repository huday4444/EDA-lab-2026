import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Physical constants
q = 1.602e-19       # Electron charge (C)
k = 1.3806e-23      # Boltzmann constant (J/K)
Eg = 1.12           # Silicon bandgap energy (eV)
n = 1.2             # Ideality factor
T0 = 300.0          # Reference temperature (27 °C in Kelvin)
Is0 = 1e-12         # Saturation current at reference T0 (A)

# Voltage range (0 to 0.8 V)
V = np.linspace(0, 0.8, 200)
temps_C = [25, 50, 75, 100]

plt.figure(figsize=(8, 5.5))

data_dict = {'V_D (V)': V}

for T_C in temps_C:
    T_K = T_C + 273.15
    VT = (k * T_K) / q  # Thermal voltage V_T = kT/q
    
    # Temperature variation of reverse saturation current I_s(T)
    Is = Is0 * ((T_K / T0) ** (3.0 / n)) * np.exp((Eg / (n * VT)) * (1.0 - T0 / T_K))
    
    # Shockley Diode Equation
    I = Is * (np.exp(V / (n * VT)) - 1)  # Current in Amperes
    I_mA = I * 1e3                        # Convert to mA
    data_dict[f'I_D_{T_C}C (mA)'] = I_mA
    
    plt.plot(V, I_mA, linewidth=2, label=f'$T = {T_C}^\\circ$C ({T_K:.0f} K)')

# Formatting & styling
plt.title('Diode $I-V$ Characteristics at Different Ambient Temperatures', fontsize=13, fontweight='bold')
plt.xlabel('Forward Voltage $V_D$ (V)', fontsize=11)
plt.ylabel('Forward Current $I_D$ (mA)', fontsize=11)
plt.ylim(0, 50)
plt.xlim(0, 0.8)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(title='Ambient Temp ($T$)', fontsize=10)
plt.tight_layout()

# Save at 350 DPI
plt.savefig('Diode_IV_Temperature_Characteristics.png', dpi=350)
plt.show()

# Export dataset to CSV
pd.DataFrame(data_dict).to_csv('Diode_IV_Temperature.csv', index=False)