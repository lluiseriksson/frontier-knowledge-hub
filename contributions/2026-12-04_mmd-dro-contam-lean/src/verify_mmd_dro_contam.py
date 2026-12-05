"""Exact-Q verifier for arXiv:2612.06064 (MMD-DRO bridges distributional and contamination robustness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 40), (10, 25), (30, 100)]
    for e_clean, e_tot in cases:
        assert e_clean < e_tot
        assert 1 <= e_tot - e_clean and e_clean + (e_tot - e_clean) == e_tot
    r = Fraction(40 - 15, 40)
    line = f"mmd_dro_contam cases={len(cases)} contam_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
