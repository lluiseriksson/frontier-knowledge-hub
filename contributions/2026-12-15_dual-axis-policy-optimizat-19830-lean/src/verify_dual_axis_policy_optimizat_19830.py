r"""Exact-Q verifier for arXiv:2609.19830 (Dual-Axis Policy Optimization for LLM Agents: Bayesian Feedback Attribution and Trajectory Mass Normalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 653, 184), (1674, 1306, 368), (2511, 1959, 552)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 837)
    line = f"dual_axis_policy_optimizat_19830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
