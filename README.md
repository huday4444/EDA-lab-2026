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

Verify the environment setup by running:

```bash
python check_setup.py
```

This prints the installed versions of Python, NumPy, Pandas, and Matplotlib, along with the roll number and date of birth added during the Git branching and GitHub round-trip exercises, and opens a smoke-test plot window.

---

## Git Workflow Summary (E2–E5)

* **`.gitignore`:** Configured to exclude simulator and temporary artifacts (`*.log`, `*.out`).
* **Branching & Merging (`branch-check`):** Created a separate branch to add the roll number print statement in `check_setup.py`, committed the change, and merged it back into `main`.
* **Merge Conflict Resolution (`rogue-label`):** Deliberately edited the same axis-label line on two branches to trigger a merge conflict, resolved the conflict by keeping the clean LaTeX-formatted mathematical axis label for publication-quality plots, and committed the resolution.
* **GitHub Sync:** Published the repository to GitHub, cloned it into a separate local directory, committed the date of birth update, pushed to `origin/main`, and pulled the commit back into the primary local repository.

---

## Repository Contents & How to Run

Keep all CSV/Excel data files (such as `MOSFET_ID_VDS.csv`) in the repository directory so relative paths work without modification.

| Exercise | File | Description | How to Run |
| :--- | :--- | :--- | :--- |
| **E1–E5** | `check_setup.py` | Verifies Python/package installation and Git exercises | `python check_setup.py` |
| **E6** | `idvdplt.py` | Loads `MOSFET_ID_VDS.csv` and inspects columns, shape, and summary statistics | `python idvdplt.py` |
| **E7** | `plttidvd.py` | Plots the MOSFET $I_D\text{–}V_{DS}$ family of output characteristics (`output_characteristics.png`, 300 dpi) | `python plttidvd.py` |
| **E8** | `output_conduct.py` | Computes differential output conductance $g_d = dI_D/dV_{DS}$ using `np.gradient` and plots it | `python output_conduct.py` |
| **E9** | `trans_conduct.py` | Plots transfer characteristics ($I_D\text{–}V_{GS}$) and transconductance ($g_m$) side by side using `plt.subplots` | `python trans_conduct.py` |
| **E10** | `lin_plot.py`, `10th.py` | Performs linear extrapolation using `np.polyfit` to estimate threshold voltage $V_T$ | `python 10th.py` / `python lin_plot.py` |
| **E11** | `11th.py` | Loads and plots diode $I\text{–}V$ characteristics across ambient temperatures (saved at 350 dpi) | `python 11th.py` |
| **E12** | `12th.py` | Computes and plots analytical n-channel MOSFET $I_D\text{–}V_{DS}$ curves using SPICE Level 1 and Level 3 models (saved at 350 dpi) | `python 12th.py` |
| **Bonus** | `bonus1.py`, `bonus2.py` | Additional EDA plotting and analysis scripts | `python bonus1.py` / `python bonus2.py` |
````[cite: 27, 37]
* 4de46c9 second print statement
* ccee3a4 initial print statement
* e42ac82 add gitignore for logs and outputs
* 51b0a10 third print statement
* 4de46c9 second print statement
* ccee3a4 initial print statement
* e42ac82 add gitignore for logs and outputs
