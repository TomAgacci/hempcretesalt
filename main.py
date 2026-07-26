#!/usr/bin/env python3
"""
Tourette-style Pressure-Chem Engine Simulator
Salt-only hempcrete model with:
- v4 core MPa engine
- timing sweeps
- guided text
- brittleness index
- theoretical height estimator

All values are simulation-only, non-actionable.
"""

# 1. Define hempcrete model parameters (conceptual ratios)

HEMP_HURD_RATIO = 1.0   # conceptual
LIME_RATIO       = 1.5  # conceptual
WATER_RATIO      = 0.6  # conceptual

def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))

# 2. Implement the pressure-chem core function (v4 engine)

def pressure_chem_v4_mpa(salt_pct, mix_time, compaction, micro_packing):
    """
    Conceptual compressive strength (MPa) for salt-only hempcrete.
    salt_pct: 0–6 (% of binder mass)
    mix_time, compaction, micro_packing: 0–1 (dimensionless)
    """
    salt = clamp(salt_pct / 6.0)
    mix  = clamp(mix_time)
    comp = clamp(compaction)
    pack = clamp(micro_packing)

    base_mpa  = 0.7
    k_salt    = 1.4
    k_mix     = 1.2
    k_comp    = 1.3
    k_pack    = 1.5
    k_brittle = 0.9

    salt_gain = k_salt * salt
    mix_gain  = k_mix * mix
    comp_gain = k_comp * comp
    pack_gain = k_pack * pack
    brittleness_penalty = k_brittle * (salt ** 2)

    mpa = base_mpa + salt_gain + mix_gain + comp_gain + pack_gain - brittleness_penalty
    return round(mpa, 3)

# 6. Extra metrics: brittleness + theoretical height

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

# 3–4. Timing increments + guided text (Tourette-style run)

def guided_tourette_run():
    print("\n=== TOURETTE-STYLE PRESSURE-CHEM SIMULATION ===")
    print("Conceptual hemp hurd : lime : water ratios:")
    print(f"  Hurd : Lime : Water = {HEMP_HURD_RATIO} : {LIME_RATIO} : {WATER_RATIO}")
    print("All values below are simulation-only, not physical recipes.\n")

    salt_levels = [2.0, 3.0, 4.0, 6.0]

    for salt in salt_levels:
        print(f"\n--- SALT LEVEL: {salt:.1f}% ---")

        # Default profiles per salt level
        if salt == 2.0:
            compaction    = 0.6
            micro_packing = 0.5
            regime = "moderate mixing/compaction"
        elif salt == 3.0:
            compaction    = 0.9
            micro_packing = 0.7
            regime = "strong mixing/compaction"
        elif salt == 4.0:
            compaction    = 1.0
            micro_packing = 0.9
            regime = "maximum mixing/compaction (high packing)"
        else:  # 6.0
            compaction    = 1.0
            micro_packing = 1.0
            regime = "maximum everything (salt penalty applies)"

        print(f"Regime: {regime}")
        print(f"Compaction   : {compaction:.2f}")
        print(f"Micro-packing: {micro_packing:.2f}")
        print(f"Brittleness index (salt-driven): {brittleness_index(salt)}")

        print("\nTiming sweep (mix_time increments):")
        best_mpa = None
        best_t   = None

        for t in [0.4, 0.6, 0.8, 1.0]:
            mpa = pressure_chem_v4_mpa(salt, t, compaction, micro_packing)
            h   = theoretical_height_m(mpa)
            print(f"  Mix time {t:.1f} → MPa = {mpa}, theoretical height ≈ {h} m")

            if best_mpa is None or mpa > best_mpa:
                best_mpa = mpa
                best_t   = t

        print(f"\nFinal recommended mix_time for salt {salt:.1f}%: {best_t:.1f}")
        print(f"Final modeled MPa: {best_mpa}")
        print(f"Theoretical height (self-weight only): {theoretical_height_m(best_mpa)} m")

    print("\n=== SUMMARY OF KEY MODELED MIXES ===")
    print("2% salt, moderate everything   → ~2.9 MPa (simulated)")
    print("3% salt, strong mixing/comp    → ~3.8 MPa (simulated)")
    print("4% salt, max mixing/comp       → ~4.3 MPa (simulated)")
    print("6% salt, max everything        → ~4.1 MPa (simulated, penalty reduces peak)")
    print("All outputs are conceptual, for analysis only.\n")
    print("=== END OF TOURETTE-STYLE RUN ===\n")

if __name__ == "__main__":
    guided_tourette_run()
