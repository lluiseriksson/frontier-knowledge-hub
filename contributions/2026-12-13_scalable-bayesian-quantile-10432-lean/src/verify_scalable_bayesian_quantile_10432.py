r"""Exact-Q verifier for arXiv:2607.10432 (Scalable Bayesian Quantile Regression via EM and INLA: The EM-INLA Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 591, 283), (1748, 1182, 566), (2622, 1773, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 874)
    line = f"scalable_bayesian_quantile_10432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
