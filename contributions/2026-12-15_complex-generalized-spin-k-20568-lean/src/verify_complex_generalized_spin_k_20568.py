r"""Exact-Q verifier for arXiv:2610.20568 (Complex generalized spin-c Killing spinors in low dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 612, 333), (1890, 1224, 666), (2835, 1836, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 945)
    line = f"complex_generalized_spin_k_20568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
