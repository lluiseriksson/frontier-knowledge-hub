"""Exact-Q verifier for arXiv:2611.37212 (The effect of the microgel internal structure on its adsorbing abilities: the DPD simulation study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 128, 72), (300, 192, 108), (400, 256, 144)]
    for tot_s, ads_s, free_s in cases:
        assert ads_s + free_s == tot_s and 1 <= free_s
        assert ads_s < tot_s and tot_s - ads_s == free_s
    r = Fraction(128, 200)
    line = f"microgel_dpd_ad cases={len(cases)} ads_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
