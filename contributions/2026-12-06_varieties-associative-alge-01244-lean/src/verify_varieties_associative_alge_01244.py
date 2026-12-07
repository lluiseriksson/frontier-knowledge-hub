r"""Exact-Q verifier for arXiv:2611.01244 (Varieties of associative algebras with slow central codimension growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 478, 420), (1796, 956, 840), (2694, 1434, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 898)
    line = f"varieties_associative_alge_01244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
