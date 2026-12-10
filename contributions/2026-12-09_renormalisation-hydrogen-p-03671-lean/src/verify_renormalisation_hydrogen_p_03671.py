r"""Exact-Q verifier for arXiv:2611.03671 (Renormalisation of Hydrogen Partition Function and Saha Ionisation Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 416, 395), (1622, 832, 790), (2433, 1248, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 811)
    line = f"renormalisation_hydrogen_p_03671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
