import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("MOSFET_ID_VGS.csv")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

colors = ['tab:blue', 'tab:orange', 'tab:green', 'tab:red']
vds_values = sorted(df['V_DS (V)'].unique())

peak_gm_overall = -1
peak_vgs_overall = None
peak_vds_overall = None

for i, vds in enumerate(vds_values):
    sub = df[df['V_DS (V)'] == vds].sort_values('V_GS (V)')
    vgs = sub['V_GS (V)'].values
    id_mA = sub['I_D (mA)'].values
    
    # Compute transconductance gm = d(I_D)/d(V_GS) in mS
    gm = np.gradient(id_mA, vgs)
    
    # Plot I_D and g_m curves
    ax1.plot(vgs, id_mA, marker='o', color=colors[i], label=f'$V_{{DS}} = {vds}$ V')
    ax2.plot(vgs, gm, marker='s', color=colors[i], label=f'$V_{{DS}} = {vds}$ V')
    
    max_idx = np.argmax(gm)
    if gm[max_idx] > peak_gm_overall:
        peak_gm_overall = gm[max_idx]
        peak_vgs_overall = vgs[max_idx]
        peak_vds_overall = vds


ax2.plot(peak_vgs_overall, peak_gm_overall, marker='*', markersize=15, 
         color='gold', markeredgecolor='black', label='Peak $g_m$')

ax2.annotate(f'Peak $g_m = {peak_gm_overall:.2f}$ mS\nat $V_{{GS}} = {peak_vgs_overall:.1f}$ V',
             xy=(peak_vgs_overall, peak_gm_overall),
             xytext=(peak_vgs_overall - 2.2, peak_gm_overall - 2.8),
             arrowprops=dict(facecolor='black', shrink=0.08, width=1, headwidth=6),
             fontsize=9, fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.3", fc="yellow", ec="black", lw=1, alpha=0.8))


ax1.set_title('Drain Current $I_D$ vs $V_{GS}$', fontsize=13, fontweight='bold')
ax1.set_xlabel('$V_{GS}$ (V)', fontsize=11)
ax1.set_ylabel('$I_D$ (mA)', fontsize=11)
ax1.grid(True, linestyle='--', alpha=0.7)
ax1.legend(title='Drain Voltage', fontsize=9)


ax2.set_title('Transconductance $g_m = \\frac{\\partial I_D}{\\partial V_{GS}}$ vs $V_{GS}$', fontsize=13, fontweight='bold')
ax2.set_xlabel('$V_{GS}$ (V)', fontsize=11)
ax2.set_ylabel('$g_m$ (mS)', fontsize=11)
ax2.grid(True, linestyle='--', alpha=0.7)
ax2.legend(title='Drain Voltage', fontsize=9)

plt.tight_layout()
plt.savefig('MOSFET_ID_gm_all_VDS.png', dpi=300)
plt.show()