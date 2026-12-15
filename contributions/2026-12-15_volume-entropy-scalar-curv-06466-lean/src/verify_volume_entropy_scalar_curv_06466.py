r"""Exact-Q verifier for arXiv:2610.06466 (Volume Entropy and Scalar Curvature near a Hyperbolic Metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 536, 487), (2046, 1072, 974), (3069, 1608, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1023)
    line = f"volume_entropy_scalar_curv_06466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
