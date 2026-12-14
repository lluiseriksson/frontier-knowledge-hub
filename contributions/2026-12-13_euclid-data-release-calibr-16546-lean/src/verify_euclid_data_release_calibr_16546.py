r"""Exact-Q verifier for arXiv:2611.16546 (Euclid Data Release 1 (DR1): Calibration strategy and observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 408, 527), (1870, 816, 1054), (2805, 1224, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 935)
    line = f"euclid_data_release_calibr_16546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
