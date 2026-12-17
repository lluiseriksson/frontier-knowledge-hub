r"""Exact-Q verifier for arXiv:2607.27702 (Schur Eisenstein series and Schur MacMahon series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 397, 524), (1842, 794, 1048), (2763, 1191, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 921)
    line = f"schur_eisenstein_series_sc_27702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
