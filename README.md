# Relativistic QED Electron Kinetics — Stochastic Monte Carlo Simulation

This component implements the algorithmic definition and computational modeling of electron kinetics within the relativistic Quantum Electrodynamics (QED) regime under ultra-intense laser fields. It evaluates radiation reaction forces and stochastic energy depletion through quantum emission processes.

## 📊 Visual Output

The script renders a comprehensive layout composed of two analytical views:
* **Electron Kinetics under Ultra-Short Pulse Laser (Exawatt):** A temporal tracking of the electron's Lorentz factor (\(\gamma\)). It displays continuous classical acceleration interleaved with discrete, non-deterministic drop stars marking \(\gamma\)-photon emission events (Quantum Jumps) derived from Monte Carlo selection.
* **Quantum Parameter Tracking:** A 2D timeline monitoring the invariant quantum parameter \(\chi_e\). It superimposes a dashed horizontal line at the Schwinger Critical Threshold (\(\chi_e = 1\)) to visually map the transition into strong-field QED effects.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Computes the invariant parameter via \(\chi_e \approx (E_{\text{laser}} / E_{\text{Schwinger}}) \cdot \gamma\) and utilizes a Russian Roulette Monte Carlo rate equation \(P = 0.15 \cdot (1 - e^{-\chi_e^2})\) to determine stochastic radiation emission.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Employs an iterative time-stepping loop at the attosecond scale (\(10^{-18}\) s) to capture high-frequency relativistic field couplings.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```
2. Run the computational script:
   ```bash
   python relativistic_qed_electron_kinetics.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
