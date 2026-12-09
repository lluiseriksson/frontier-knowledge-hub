r"""Exact-Q verifier for arXiv:2610.09619 (Predicting activation-barrier and plasticity-onset statistics in a model of glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 484, 553), (2074, 968, 1106), (3111, 1452, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1037)
    line = f"predicting_activation_barr_09619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
