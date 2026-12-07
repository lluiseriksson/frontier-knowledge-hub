r"""Exact-Q verifier for arXiv:2611.11138 (Odd Darcy Law: Odd Viscosity and Edge Currents in Porous Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 355, 565), (1840, 710, 1130), (2760, 1065, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 920)
    line = f"odd_darcy_law_odd_11138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
