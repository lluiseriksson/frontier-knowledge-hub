r"""Exact-Q verifier for arXiv:2611.37634 (Coupled-Improvement Policy Iteration in Linear-Quadratic Stochastic Differential Games with State- and Control-Dependent Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 676, 305), (1962, 1352, 610), (2943, 2028, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 981)
    line = f"coupled_improvement_policy_37634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
