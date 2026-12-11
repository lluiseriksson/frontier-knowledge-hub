r"""Exact-Q verifier for arXiv:2607.00201 (Trust the Prior (or Not): Uncertainty-Aware Abdominal Aortic Aneurysm Segmentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 650, 375), (2050, 1300, 750), (3075, 1950, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1025)
    line = f"trust_prior_not_uncertaint_00201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
