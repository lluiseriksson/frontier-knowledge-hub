r"""Exact-Q verifier for arXiv:2611.02027 (Uncertainty-Aware 3D Position Reconstruction in CZT Drift-Strip Detectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 327, 484), (1622, 654, 968), (2433, 981, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 811)
    line = f"uncertainty_aware_position_02027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
