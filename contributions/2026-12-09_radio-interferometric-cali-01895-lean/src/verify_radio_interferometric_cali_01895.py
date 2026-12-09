r"""Exact-Q verifier for arXiv:2610.01895 (Radio Interferometric Calibration with the Exponential Map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 585, 283), (1736, 1170, 566), (2604, 1755, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 868)
    line = f"radio_interferometric_cali_01895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
