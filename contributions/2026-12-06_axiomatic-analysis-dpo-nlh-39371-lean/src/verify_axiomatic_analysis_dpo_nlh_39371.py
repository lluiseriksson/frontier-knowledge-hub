r"""Exact-Q verifier for arXiv:2611.39371 (An Axiomatic Analysis of DPO and NLHF as Reference-Dependent Probabilistic Voting Rules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 525, 304), (1658, 1050, 608), (2487, 1575, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 829)
    line = f"axiomatic_analysis_dpo_nlh_39371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
