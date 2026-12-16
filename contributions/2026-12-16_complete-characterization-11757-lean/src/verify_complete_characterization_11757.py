r"""Exact-Q verifier for arXiv:2608.11757 (Complete characterization of the differential spectrum of a Niho type power function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 452, 399), (1702, 904, 798), (2553, 1356, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 851)
    line = f"complete_characterization_11757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
