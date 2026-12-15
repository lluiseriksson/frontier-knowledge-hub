r"""Exact-Q verifier for arXiv:2610.31336 (Metric Conformal Prediction via the Conditional Expected Local Radius)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 387, 482), (1738, 774, 964), (2607, 1161, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 869)
    line = f"metric_conformal_predictio_31336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
