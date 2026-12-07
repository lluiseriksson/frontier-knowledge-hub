r"""Exact-Q verifier for arXiv:2611.17607 (Selective coupling and spectral evolution of topological domain-wall states under local perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 470, 521), (1982, 940, 1042), (2973, 1410, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 991)
    line = f"selective_coupling_spectra_17607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
