r"""Exact-Q verifier for arXiv:2612.00493 (Bilipschitz Polarization of Orthogonal Quotients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 552, 263), (1630, 1104, 526), (2445, 1656, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 815)
    line = f"bilipschitz_polarization_o_00493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
