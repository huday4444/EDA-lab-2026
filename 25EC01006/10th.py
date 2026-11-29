import pandas as pd
import numpy as np

print("Running E10: Threshold Extraction...")

df_vgs = pd.read_csv('MOSFET_ID_VGS.csv')

df_sat = df_vgs[df_vgs['V_DS (V)'] == 5.0].reset_index(drop=True)

vgs = df_sat['V_GS (V)'].values
id_mA = df_sat['I_D (mA)'].values

sqrt_id = np.sqrt(id_mA)

m, c = np.polyfit(vgs, sqrt_id, 1)

vt_extracted = -c / m

print(f"Extracted Threshold Voltage (VT): {vt_extracted:.4f} V")
