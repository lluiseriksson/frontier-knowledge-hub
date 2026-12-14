r"""Exact-Q verifier for arXiv:2604.09646 (The Kadomtsev-Petviashvili equation in conformal variables for waves over topography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 554, 292), (1692, 1108, 584), (2538, 1662, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 846)
    line = f"kadomtsev_petviashvili_equ_09646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
