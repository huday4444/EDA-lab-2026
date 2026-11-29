# EC2L104: Introduction to EDA Tools — Lab Repository

* **Name:** G V N Huday Chowdary
* **Roll Number:** 25EC01006
* **Course:** EC2L104 – Introduction to EDA Tools (Dr. Akshay K)
* **Department:** Electronics and Communication Engineering, IIT Bhubaneswar
* **Repository:** https://github.com/huday4444/25EC01006

---

## Prerequisites & Setup

Ensure Python 3 is installed, then install the required packages:

```bash
pip install numpy pandas matplotlib openpyxl
```

---

## E1: Environment Verification (`check_setup.py`)

Terminal output after running `python check_setup.py`:

```text
<Paste check_setup.py here of output python terminal>
```

---

## E2: Commit History (`git log`)

Output of `git log --oneline --graph`:

```text
<Paste --graph --oneline git here log of output>
```

---

## E4: Merge Conflict Resolution

* **Version kept:** `<e.g., LaTeX-formatted label r'$I_D$ (mA)'>`
* **Reason:** `<Write 1-2 sentences explaining which version you kept and why.>`

---

## E5: GitHub Round-Trip Verification

* **Round-trip commit hash:** `<Paste the commit hash from git log -1 --oneline here>`

---

## How to Run the Scripts (E6–E12)

Keep all CSV/Excel data files in the repository directory so relative paths work without modification.

| Exercise | Script Name | Description | How to Run |
| :--- | :--- | :--- | :--- |
| **E1–E5** | `check_setup.py` | Verifies Python/package setup and Git exercises | `python check_setup.py` |
| **E6** | `<e6_read_data.py>` | Loads $I_D\text{–}V_{DS}$ dataset; prints columns, shape, and summary | `python <e6_read_data.py>` |
| **E7** | `<e7_output_char.py>` | Plots $I_D\text{–}V_{DS}$ family of curves (saved at 300 dpi) | `python <e7_output_char.py>` |
| **E8** | `<e8_conductance.py>` | Computes and plots $g_d = dI_D/dV_{DS}$ via `np.gradient` | `python <e8_conductance.py>` |
| **E9** | `<e9_transconductance.py>` | Plots $I_D$ and $g_m$ side by side; marks peak $g_m$ | `python <e9_transconductance.py>` |
| **E10** | `<e10_vt_extraction.py>` | Extracts threshold voltage $V_T$ using `np.polyfit` | `python <e10_vt_extraction.py>` |
| **E11** | `<e11_diode_iv.py>` | Plots diode $I\text{–}V$ curves across temperatures (saved at 350 dpi) | `python <e11_diode_iv.py>` |
| **E12** | `<e12_mosfet_spice.py>` | Plots analytical SPICE Level 1 & Level 3 $I_D\text{–}V_{DS}$ curves (350 dpi) | `python <e12_mosfet_spice.py>` |

---

## Key Extracted Results

* **E8 – Output Resistance ($r_o = 1/g_d$ at highest $V_{GS}$ in saturation):** `<value> kΩ`
* **E9 – Peak Transconductance ($g_{m,\text{max}}$):** `<value> mS at V_GS = <value> V`
* **E10 – Extracted Threshold Voltage ($V_T$):** `<value> V`* 51b0a10 third print statement
* 4de46c9 second print statement
* ccee3a4 initial print statement
* e42ac82 add gitignore for logs and outputs
* 51b0a10 third print statement
* 4de46c9 second print statement
* ccee3a4 initial print statement
* e42ac82 add gitignore for logs and outputs
