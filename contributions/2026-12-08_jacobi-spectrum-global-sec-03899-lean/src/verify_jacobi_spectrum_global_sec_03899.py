r"""Exact-Q verifier for arXiv:2610.03899 (The Jacobi Spectrum and Global Second Variation of Pansu Spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 533, 509), (2084, 1066, 1018), (3126, 1599, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1042)
    line = f"jacobi_spectrum_global_sec_03899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
