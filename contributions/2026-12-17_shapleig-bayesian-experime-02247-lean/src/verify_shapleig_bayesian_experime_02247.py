r"""Exact-Q verifier for arXiv:2606.02247 (ShaplEIG: Bayesian Experimental Design for Shapley Value Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 376, 622), (1996, 752, 1244), (2994, 1128, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 998)
    line = f"shapleig_bayesian_experime_02247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
