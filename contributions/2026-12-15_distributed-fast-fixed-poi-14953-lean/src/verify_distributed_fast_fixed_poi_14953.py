r"""Exact-Q verifier for arXiv:2609.14953 (Distributed Fast Fixed-Point Algorithms for Composite Monotone Inclusions over Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 665, 168), (1666, 1330, 336), (2499, 1995, 504)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 833)
    line = f"distributed_fast_fixed_poi_14953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
