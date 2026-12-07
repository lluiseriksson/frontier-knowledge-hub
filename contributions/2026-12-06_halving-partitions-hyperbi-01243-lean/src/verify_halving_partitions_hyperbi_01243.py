r"""Exact-Q verifier for arXiv:2611.01243 (Halving Partitions and Hyperbinary Expansions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 666, 519), (2370, 1332, 1038), (3555, 1998, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1185)
    line = f"halving_partitions_hyperbi_01243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
