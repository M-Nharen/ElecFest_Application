# RC Filter Design and Analysis

This repository contains LTspice simulation files (`.asc`) for a Low-Pass Filter and a designed Band-Pass Filter (1 kHz - 10 kHz). Below is the full mathematical derivation for both circuits.

---

## 1. Low-Pass Filter (LPF) Analysis
**Circuit Parameters:** $R = 500\,\Omega$, $C = 50\,\mu\text{F}$

### Transfer Function Derivation
Using the voltage divider rule in the s-domain ($Z_C = 1/sC$):
$$H(s) = \frac{V_{out}(s)}{V_{in}(s)} = \frac{1/sC}{R + 1/sC}$$

Multiplying numerator and denominator by $sC$:
$$H(s) = \frac{1}{1 + sRC}$$

### Cutoff Frequency ($f_c$)
The cutoff occurs when the magnitude $|H(j\omega)| = 1/\sqrt{2}$, which happens when $\omega RC = 1$:
$$f_c = \frac{1}{2\pi RC} = \frac{1}{2\pi (500)(50 \times 10^{-6})} \approx 6.37\,\text{Hz}$$

---

## 2. Band-Pass Filter (BPF) Analysis
**Circuit Parameters:** $R_1 = 1600\,\Omega, C_1 = 10\,\text{nF}$ (LPF Stage) | $R_2 = 1600\,\Omega, C_2 = 100\,\text{nF}$ (HPF Stage)

### Full Transfer Function Derivation (Nodal Analysis)
To account for the **loading effect** of the second stage on the first, we apply KCL at the middle node ($V_x$):

1. **KCL at $V_x$:**
   $$\frac{V_x - V_{in}}{R_1} + \frac{V_x}{1/sC_1} + \frac{V_x}{R_2 + 1/sC_2} = 0$$

2. **Output Relation:**
   $$V_{out} = V_x \left( \frac{R_2}{R_2 + 1/sC_2} \right) \implies V_x = V_{out} \frac{1 + sR_2C_2}{sR_2C_2}$$

3. **Substituting $V_x$ and simplifying:**
   $$H(s) = \frac{sR_2C_2}{s^2(R_1C_1R_2C_2) + s(R_1C_1 + R_2C_2 + R_1C_2) + 1}$$

### Frequency Response Details
Substituting $s = j\omega$, we find the magnitude:
$$|H(j\omega)| = \frac{\omega R_2C_2}{\sqrt{(1 - \omega^2 R_1C_1R_2C_2)^2 + [\omega(R_1C_1 + R_2C_2 + R_1C_2)]^2}}$$

#### A. Maximum Gain ($|H|_{max}$)
The peak occurs at the resonant frequency $\omega_0 = 1/\sqrt{R_1C_1R_2C_2}$. At this point, the real terms in the denominator cancel out, leaving:

$$|H|_{max} = \frac{R_2C_2}{R_1C_1 + R_2C_2 + R_1C_2}$$

**Plugging in our circuit values:**
* $R_1C_1 = 1600 \times 10 \times 10^{-9} = 1.6 \times 10^{-5}$
* $R_2C_2 = 1600 \times 100 \times 10^{-9} = 1.6 \times 10^{-4}$
* $R_1C_2 = 1600 \times 100 \times 10^{-9} = 1.6 \times 10^{-4}$

$$|H|_{max} = \frac{1.6 \times 10^{-4}}{(1.6 \times 10^{-5}) + (1.6 \times 10^{-4}) + (1.6 \times 10^{-4})}$$

$$|H|_{max} = \frac{1.6 \times 10^{-4}}{3.36 \times 10^{-4}} \approx 0.476$$

**In Decibels:**
$$Gain_{dB} = 20 \cdot \log_{10}(0.476) \approx -6.45\text{ dB}$$

#### B. Cutoff Frequencies ($f_L$ and $f_H$)
The cutoffs are found by solving $|H(j\omega)| = \frac{|H|_{max}}{\sqrt{2}}$. This yields the quadratic equation in $\omega^2$:
$$a^2(\omega^2)^2 - (2a + b^2)\omega^2 + 1 = 0$$
Where $a = R_1C_1R_2C_2$ and $b = R_1C_1 + R_2C_2 + R_1C_2$.

For our design, the roots approximate to:
*   **Lower Cutoff ($f_L$):** $\approx \frac{1}{2\pi R_2C_2} \approx 995\,\text{Hz}$
*   **Upper Cutoff ($f_H$):** $\approx \frac{1}{2\pi R_1C_1} \approx 9.95\,\text{kHz}$

---

## Simulation Instructions
1. Open LTspice and load the provided `.asc` files.
2. Run AC Analysis: `.ac dec 100 10 100k`.
3. Observe the LPF roll-off at **6.37 Hz** and the BPF passband between **~1 kHz and 10 kHz**.
