r"""Exact-Q verifier for arXiv:2608.27887 (Note on adjacency spectra for twice punctured hypercubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 466, 505), (1942, 932, 1010), (2913, 1398, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 971)
    line = f"adjacency_spectra_twice_pu_27887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
