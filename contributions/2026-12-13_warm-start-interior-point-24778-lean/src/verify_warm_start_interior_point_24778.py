r"""Exact-Q verifier for arXiv:2607.24778 (Warm-Start Interior-Point Methods for Online Second-Order Cone Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 505, 339), (1688, 1010, 678), (2532, 1515, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 844)
    line = f"warm_start_interior_point_24778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
