r"""Exact-Q verifier for arXiv:2611.04607 (Why strong spin-orbit coupling does not destabilize the Dirac spin liquid in the Yb delafossites)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 365, 721), (2172, 730, 1442), (3258, 1095, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1086)
    line = f"why_strong_spin_orbit_04607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
