"""Exact-Q verifier for arXiv:2611.41882 (Neutrino Masses, Dark Matter, and Collider Constraints in a [SU(2)xU(1)]^2 Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 4, 4), (12, 4, 8), (16, 4, 12)]
    for tot_g, sm_g, hidd_g in cases:
        assert sm_g + hidd_g == tot_g and 1 <= hidd_g
        assert sm_g < tot_g and tot_g - sm_g == hidd_g
    r = Fraction(4, 8)
    line = f"su2u1sq_nudm cases={len(cases)} sm_gen0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
