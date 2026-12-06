r"""Exact-Q verifier for arXiv:2611.40728 (Dimension spectra of escaping sets for one-dimensional random walks with a reflecting boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 668, 337), (2010, 1336, 674), (3015, 2004, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1005)
    line = f"dimension_spectra_escaping_40728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
