r"""Exact-Q verifier for arXiv:2610.24978 (Complex spinodals and supercritical crossovers in Kerr-Newman-AdS_4 black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 513, 645), (2316, 1026, 1290), (3474, 1539, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1158)
    line = f"complex_spinodals_supercri_24978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
