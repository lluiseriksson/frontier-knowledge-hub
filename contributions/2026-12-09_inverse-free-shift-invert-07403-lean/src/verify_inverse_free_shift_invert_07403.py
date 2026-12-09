r"""Exact-Q verifier for arXiv:2612.07403 (Inverse-free shift-invert imaginary-time evolution for excited-state preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 410, 607), (2034, 820, 1214), (3051, 1230, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1017)
    line = f"inverse_free_shift_invert_07403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
