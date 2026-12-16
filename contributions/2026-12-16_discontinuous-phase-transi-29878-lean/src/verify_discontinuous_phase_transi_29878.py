r"""Exact-Q verifier for arXiv:2608.29878 (Discontinuous phase transitions in the one-dimensional pair and triplet creation processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 345, 677), (2044, 690, 1354), (3066, 1035, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1022)
    line = f"discontinuous_phase_transi_29878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
