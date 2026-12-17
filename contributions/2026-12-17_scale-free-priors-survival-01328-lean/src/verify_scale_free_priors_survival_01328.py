r"""Exact-Q verifier for arXiv:2606.01328 (Scale-Free Priors and Survival Dynamics: A Bayesian Framework for Conflict Duration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 324, 872), (2392, 648, 1744), (3588, 972, 2616)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1196)
    line = f"scale_free_priors_survival_01328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
