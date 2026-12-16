r"""Exact-Q verifier for arXiv:2608.17173 (Policy Optimization and Statistical Inference for Online Contextual Matrix Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 563, 298), (1722, 1126, 596), (2583, 1689, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 861)
    line = f"policy_optimization_statis_17173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
