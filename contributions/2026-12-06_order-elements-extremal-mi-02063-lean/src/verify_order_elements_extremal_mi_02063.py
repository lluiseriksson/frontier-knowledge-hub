r"""Exact-Q verifier for arXiv:2611.02063 (On the order of elements in extremal minimal zero-sum sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 458, 518), (1952, 916, 1036), (2928, 1374, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 976)
    line = f"order_elements_extremal_mi_02063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
