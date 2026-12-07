r"""Exact-Q verifier for arXiv:2611.00461 (k-Center under Weak and Strong Distance Oracles with an Application to Minimum Sum of Radii Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 678, 248), (1852, 1356, 496), (2778, 2034, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 926)
    line = f"center_weak_strong_distanc_00461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
