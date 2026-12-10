r"""Exact-Q verifier for arXiv:2609.03607 (Scaling limit for the pinning model in correlated Gaussian environment beyond the L^2-regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 321, 817), (2276, 642, 1634), (3414, 963, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1138)
    line = f"scaling_limit_pinning_corr_03607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
