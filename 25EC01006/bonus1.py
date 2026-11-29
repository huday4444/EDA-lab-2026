import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------
# 1. Generate synthetic data
# ---------------------------------------------------------------
IS = 1e-12       # A, reverse saturation current (fixed)
Vt = 0.02585        # V, thermal voltage at room temperature
n_list = [1.0, 1.5, 2.0]

vd = np.arange(0, 0.8 + 1e-9, 0.01)  # 0 to 0.8 V in 0.01 V steps

diode_data = {}
for n in n_list:
    id_ = IS * (np.exp(vd / (n * Vt)) - 1)
    diode_data[n] = id_

# ---------------------------------------------------------------
# 2. Family of I_D-V_D curves, linear scale
# ---------------------------------------------------------------
plt.figure(1, figsize=(8, 6))
for n in n_list:
    plt.plot(vd, diode_data[n] * 1e3, linewidth=2, label=f'$n$ = {n}')

plt.title('Diode $I_D$-$V_D$ Characteristics (Linear Scale)', fontsize=14, fontweight='bold')
plt.xlabel('Diode Voltage, $V_D$ (V)', fontsize=12)
plt.ylabel('Diode Current, $I_D$ (mA)', fontsize=12)
plt.legend(title='Ideality factor')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('diode_iv_linear.png', dpi=300)

# ---------------------------------------------------------------
# 3. Same data, log y-axis
# ---------------------------------------------------------------
plt.figure(2, figsize=(8, 6))
for n in n_list:
    plt.semilogy(vd, diode_data[n], linewidth=2, label=f'$n$ = {n}')

plt.title('Diode $I_D$-$V_D$ Characteristics (Log Scale)', fontsize=14, fontweight='bold')
plt.xlabel('Diode Voltage, $V_D$ (V)', fontsize=12)
plt.ylabel('Diode Current, $I_D$ (A)', fontsize=12)
plt.legend(title='Ideality factor')
plt.grid(True, which='both', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('diode_iv_log.png', dpi=300)

# ---------------------------------------------------------------
# 4. Small-signal conductance g_d = dI_D/dV_D, log y-axis
# ---------------------------------------------------------------
plt.figure(3, figsize=(8, 6))
for n in n_list:
    gd = np.gradient(diode_data[n], vd)
    plt.semilogy(vd, gd, linewidth=2, label=f'$n$ = {n}')

plt.title('Diode Small-Signal Conductance $g_d = dI_D/dV_D$', fontsize=14, fontweight='bold')
plt.xlabel('Diode Voltage, $V_D$ (V)', fontsize=12)
plt.ylabel('Conductance, $g_d$ (S)', fontsize=12)
plt.legend(title='Ideality factor')
plt.grid(True, which='both', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('diode_gd_log.png', dpi=300)

plt.show()

# ---------------------------------------------------------------
# 5. Note for README.md (part 3 asks you to explain in one sentence)
# ---------------------------------------------------------------
# Suggested sentence -- paste this (or your own wording) into README.md:
print("\nFor README.md:")
print("The log-scale plot reveals that I_D grows exponentially with V_D "
      "(a straight line on a log axis) and lets all three curves, which "
      "span many orders of magnitude, be compared clearly at once -- "
      "detail the linear plot hides by compressing the low-current region "
      "near V_D = 0 into what looks like a flat line at zero.")