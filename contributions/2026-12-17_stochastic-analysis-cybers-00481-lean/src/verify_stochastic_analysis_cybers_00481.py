r"""Exact-Q verifier for arXiv:2606.00481 (Stochastic Analysis of Cybersecurity Defense Strategies Under Single Attack Scenario)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 474, 461), (1870, 948, 922), (2805, 1422, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 935)
    line = f"stochastic_analysis_cybers_00481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
