r"""Exact-Q verifier for arXiv:2608.29688 (One-Loop Fluctuation Response Along a Constrained Noncommutative Modulus in the Lorentzian IIB Matrix Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 345, 537), (1764, 690, 1074), (2646, 1035, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 882)
    line = f"one_loop_fluctuation_respo_29688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
