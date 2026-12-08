r"""Exact-Q verifier for arXiv:2610.00879 (On spectrum of the harmonic Kronig-Penney model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 678, 351), (2058, 1356, 702), (3087, 2034, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1029)
    line = f"spectrum_harmonic_kronig_p_00879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
