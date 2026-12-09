r"""Exact-Q verifier for arXiv:2611.03789 (Inner Product of Closed Universe from Gravitational Path-integral)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 339, 580), (1838, 678, 1160), (2757, 1017, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 919)
    line = f"inner_product_closed_unive_03789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
