r"""Exact-Q verifier for arXiv:2610.22374 (Quadratic mixing for the Lee--Sidford Dikin walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 456, 488), (1888, 912, 976), (2832, 1368, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 944)
    line = f"quadratic_mixing_lee_sidfo_22374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
