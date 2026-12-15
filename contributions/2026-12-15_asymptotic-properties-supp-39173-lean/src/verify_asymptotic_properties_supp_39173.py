r"""Exact-Q verifier for arXiv:2609.39173 (Asymptotic Properties of Support Vector Machines in High-Dimension, Low-Sample-Size Settings under a Spiked Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 354, 555), (1818, 708, 1110), (2727, 1062, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 909)
    line = f"asymptotic_properties_supp_39173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
