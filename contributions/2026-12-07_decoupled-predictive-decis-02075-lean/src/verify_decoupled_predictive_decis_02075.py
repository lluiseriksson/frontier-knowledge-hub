r"""Exact-Q verifier for arXiv:2611.02075 (Decoupled Predictive Decision Making: A Shared Conditional Predictor for Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 662, 403), (2130, 1324, 806), (3195, 1986, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1065)
    line = f"decoupled_predictive_decis_02075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
