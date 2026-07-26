#!/usr/bin/env python3
"""
Salt-hemp "hempcrete" simulator
- Pressure-Chem v4 core
- Brittleness index
- Theoretical max height estimator (self-weight only)

All values are simulation-only, non-actionable.
"""

def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))

def pressure_chem_v4_mpa(salt_pct, mix_time, compaction, micro_packing):
    """
    Conceptual compressive strength (MPa) for salt-only hempcrete.
    """
    salt = clamp(salt_pct / 6.0)
    mix  = clamp(mix_time)
    comp = clamp(compaction)
    pack = clamp(micro_packing)

    base_mpa = 0.7
    k_salt   = 1.4
    k_mix    = 1.2
    k_comp   = 1.3
    k_pack   = 1.5
    k_brittle = 0.9

    salt_gain = k_salt * salt
    mix_gain  = k_mix * mix
    comp_gain = k_comp * comp
    pack_gain = k_pack * pack
    brittleness_penalty = k_brittle * (salt ** 2)

    mpa = base_mpa + salt_gain + mix_gain + comp_gain + pack_gain - brittleness_penalty
    return round(mpa, 3)

def brittleness_index(salt_pct):
    """
    Brittleness index in [0,1] based on salt level.
    Higher salt → higher brittleness.
    """
    salt = clamp(salt_pct / 6.0)
    return round(clamp(salt ** 2), 3)

def theoretical_height_m(sigma_mpa, density_kg_m3=500.0, g=9.81):
    """
    Theoretical max height (m) for a vertical stack under self-weight only:
        sigma = rho * g * H  →  H = sigma / (rho * g)
    sigma_mpa is compressive strength in MPa.
    """
    sigma_pa = sigma_mpa * 1e6
    h = sigma_pa / (density_kg_m3 * g)
    return round(h, 1)

def demo_4mpa_block():
    """
    Demo for a ~4 MPa salt-hemp block configuration.
    Uses 4% salt, max mixing/compaction, high micro-packing.
    """
    salt_pct      = 4.0
    mix_time      = 1.0
    compaction    = 1.0
    micro_packing = 0.9

    mpa = pressure_chem_v4_mpa(salt_pct, mix_time, compaction, micro_packing)
    britt = brittleness_index(salt_pct)
    height_m = theoretical_height_m(mpa, density_kg_m3=500.0, g=9.81)

    print("=== ~4 MPa Salt-Hemp Block (Simulation) ===")
    print(f"Salt       : {salt_pct:.1f}%")
    print(f"Mix time   : {mix_time:.2f}")
    print(f"Compaction : {compaction:.2f}")
    print(f"Packing    : {micro_packing:.2f}")
    print(f"Modeled MPa        : {mpa} MPa")
    print(f"Brittleness index  : {britt} (0–1)")
    print(f"Theoretical height : {height_m} m (self-weight only)")
    print("===========================================")

if __name__ == "__main__":
    demo_4mpa_block()
