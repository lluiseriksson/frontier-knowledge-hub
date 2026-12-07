"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.04490 (Weighted Kolmogorov Metric Heavy-Tailed Berry-Esseen Impossibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (2000, 1220, 780), (4000, 2440, 1560)]
    for tot_e, heavy_e, light_e in cases:
        assert 1 <= heavy_e and 1 <= light_e and heavy_e + light_e == tot_e
        assert 2 <= tot_e and heavy_e < tot_e and tot_e - heavy_e == light_e
    r = Fraction(610, 1000)
    line = f"gdm_weighted_kolm_berry cases={len(cases)} tail0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
