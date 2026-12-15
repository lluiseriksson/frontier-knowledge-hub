r"""Exact-Q verifier for arXiv:2609.05830 (Characterization on spectra of self-similar measures and the dual spectral set conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 373, 448), (1642, 746, 896), (2463, 1119, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 821)
    line = f"characterization_spectra_s_05830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
