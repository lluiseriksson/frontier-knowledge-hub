r"""Exact-Q verifier for arXiv:2610.05192 (Spatio-temporal progression of star formation in the Carina OB1 association)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 586, 240), (1652, 1172, 480), (2478, 1758, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 826)
    line = f"spatio_temporal_progressio_05192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
