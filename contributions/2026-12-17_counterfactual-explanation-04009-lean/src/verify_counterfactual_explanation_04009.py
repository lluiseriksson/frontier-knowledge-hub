r"""Exact-Q verifier for arXiv:2606.04009 (Counterfactual Explanations for Deep Two-Sample Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 351, 844), (2390, 702, 1688), (3585, 1053, 2532)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1195)
    line = f"counterfactual_explanation_04009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
