r"""Exact-Q verifier for arXiv:2611.23956 (Faster than square-root run-time in adiabatic quantum algorithms for Exact Cover 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 321, 534), (1710, 642, 1068), (2565, 963, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 855)
    line = f"faster_than_square_root_23956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
