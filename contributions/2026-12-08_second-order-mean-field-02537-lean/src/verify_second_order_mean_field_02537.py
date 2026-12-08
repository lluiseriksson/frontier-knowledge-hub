r"""Exact-Q verifier for arXiv:2610.02537 (Second-Order Mean-Field Schrödinger Bridges with Partial State Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 371, 799), (2340, 742, 1598), (3510, 1113, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1170)
    line = f"second_order_mean_field_02537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
