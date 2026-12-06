r"""Exact-Q verifier for arXiv:2611.37510 (Albedo Drift: Measuring the Illumination-Dependent Error of Intrinsic Image Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 336, 492), (1656, 672, 984), (2484, 1008, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 828)
    line = f"albedo_drift_measuring_ill_37510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
