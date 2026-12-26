import numpy as np 
import matplotlib.pyplot as plt 

# ============================================================================= 
# PHYSICAL CONSTANTS (RELATIVISTIC QED REGIME) 
# ============================================================================= 
c_light = 299792458 
m_e = 9.1093837e-31 
e_c = 1.602176634e-19 
E_Schwinger = 1.32e18 # Schwinger Limit (V/m) 

# Parameters for the Appendix: Exawatt Intensity Laser (EW) 
steps = 1000 
dt = 1e-18 # Attosecond scale (as) 
time = np.linspace(0, steps * dt, steps) * 1e15 # fs 

# Initialization of kinetic vectors 
gamma = np.zeros(steps) 
chi_e = np.zeros(steps) 
emissions_x = [] 
emissions_y = [] 

# Initial conditions: Electron injected with high relativistic energy 
gamma[0] = 5000.0 # Very high initial Lorentz factor 
np.random.seed(101) 

# ============================================================================= 
# KINETIC LOOP + STOCHASTIC MONTE CARLO MODULE 
# ============================================================================= 
for t in range(1, steps): 
    # Oscillating electric field of the enriched super-critical laser 
    # We simulate an Exawatt intensity peak that pushes the local field 
    E_laser = 2.74e14 * np.sin(2 * np.pi * 0.3 * time[t]) 
    
    # Calculation of the invariant quantum parameter chi_e 
    # In QED physics: chi ~ (E_laser / E_Schwinger) * gamma 
    chi_e[t] = (abs(E_laser) / E_Schwinger) * gamma[t-1] 
 
    # Default classical time evolution 
    gamma[t] = gamma[t-1] + 15.0 * np.sin(0.1 * t) 
 
    # Monte Carlo Russian Roulette for quantum emission of gamma photons 
    # The probability increases exponentially if chi_e approaches or exceeds 1 
    emission_probability = 0.15 * (1.0 - np.exp(-chi_e[t]**2)) 
 
    if np.random.random() < emission_probability: 
        # Quantum radiation reaction: the electron gives up a large part of its energy 
        photon_energy_fraction = 0.35 * (chi_e[t] / (1.0 + chi_e[t])) 
        drop = gamma[t] * photon_energy_fraction 
        gamma[t] -= drop 
 
        # We record the stochastic event for the plot 
        emissions_x.append(time[t]) 
        emissions_y.append(gamma[t]) 

# ============================================================================= 
# GENERATION OF THE TWO ACADEMIC DIAGNOSTIC PLOTS 
# ============================================================================= 
plt.rcParams['savefig.dpi'] = 300
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True, dpi=100) 

# Upper Plot: Lorentz factor and stochastic impacts 
ax1.plot(time, gamma, color='#1f77b4', linewidth=1.8, label='Electron Energy ($\gamma$)') 
ax1.scatter(emissions_x, emissions_y, color='red', marker='*', s=80, zorder=5, label='$\gamma$ Photon Emission\n(Quantum Jump)') 
ax1.set_ylabel('Lorentz Factor ($\gamma$)', fontsize=11)
ax1.tick_params(labelsize=11) 
ax1.set_title('Electron Kinetics under Ultra-Short Pulse Laser (Exawatt)', fontsize=12, fontweight='bold') 
ax1.grid(True, linestyle=':', alpha=0.6) 
ax1.legend(loc='upper right', fontsize=10)  

# Lower Plot: Quantum Parameter crossing the critical threshold 
ax2.plot(time, chi_e, color='purple', linewidth=1.8, label='Quantum Parameter $\chi_e$') 
ax2.axhline(y=1.0, color='red', linestyle='--', linewidth=1.5, label='Schwinger Critical Threshold ($\chi = 1$)') 
ax2.set_xlabel('Interaction time (femtoseconds - fs)', fontsize=11) 
ax2.set_ylabel('Parameter $\chi_e$', fontsize=11)
ax2.tick_params(labelsize=11) 
ax2.grid(True, linestyle=':', alpha=0.6) 
ax2.legend(loc='center right', fontsize=10) 

plt.tight_layout() 
plt.show()
