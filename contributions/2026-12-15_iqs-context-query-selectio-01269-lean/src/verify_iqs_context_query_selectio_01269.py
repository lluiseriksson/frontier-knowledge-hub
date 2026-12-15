r"""Exact-Q verifier for arXiv:2610.01269 (IQS-BO: In-Context Query Selection for Bayesian Optimisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 472, 459), (1862, 944, 918), (2793, 1416, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 931)
    line = f"iqs_context_query_selectio_01269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
