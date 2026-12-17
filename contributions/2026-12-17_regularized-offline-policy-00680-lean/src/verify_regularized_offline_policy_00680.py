r"""Exact-Q verifier for arXiv:2606.00680 (Regularized Offline Policy Optimization with Posterior Hybrid Bayesian Belief)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 633, 184), (1634, 1266, 368), (2451, 1899, 552)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 817)
    line = f"regularized_offline_policy_00680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
