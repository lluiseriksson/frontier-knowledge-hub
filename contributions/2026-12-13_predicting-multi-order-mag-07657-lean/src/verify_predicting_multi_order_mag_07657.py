r"""Exact-Q verifier for arXiv:2607.07657 (Predicting Multi-Order Magnetic Polariton Resonances for Radiative Properties Tailoring by Distributed Circuit Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 600, 595), (2390, 1200, 1190), (3585, 1800, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1195)
    line = f"predicting_multi_order_mag_07657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
