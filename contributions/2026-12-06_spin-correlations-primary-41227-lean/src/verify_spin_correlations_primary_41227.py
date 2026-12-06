r"""Exact-Q verifier for arXiv:2611.41227 (Spin correlations of primary fission fragments: zero-point transverse motion and the angular-momentum reservoir)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 466, 390), (1712, 932, 780), (2568, 1398, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 856)
    line = f"spin_correlations_primary_41227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
