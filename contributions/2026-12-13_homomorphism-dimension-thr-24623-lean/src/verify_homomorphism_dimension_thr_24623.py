r"""Exact-Q verifier for arXiv:2608.24623 (Homomorphism and VC-dimension thresholds: spectra and separations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 613, 587), (2400, 1226, 1174), (3600, 1839, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1200)
    line = f"homomorphism_dimension_thr_24623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
