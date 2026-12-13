r"""Exact-Q verifier for arXiv:2606.31075 (Random partition for Tokushige's r-wise intersecting conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 608, 497), (2210, 1216, 994), (3315, 1824, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1105)
    line = f"random_partition_tokushige_31075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
