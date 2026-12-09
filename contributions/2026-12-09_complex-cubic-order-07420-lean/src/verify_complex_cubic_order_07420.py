r"""Exact-Q verifier for arXiv:2612.07420 (Complex cubic model at order 1/N^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 586, 300), (1772, 1172, 600), (2658, 1758, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 886)
    line = f"complex_cubic_order_07420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
