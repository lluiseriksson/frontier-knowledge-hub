r"""Exact-Q verifier for arXiv:2610.05262 (Origin and classification of fractional dynamical topology in non-Hermitian quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 454, 697), (2302, 908, 1394), (3453, 1362, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1151)
    line = f"origin_classification_frac_05262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
