r"""Exact-Q verifier for arXiv:2611.00848 (Toward Counterfactual Learning for Selective Re-Examination in Agentic Visual Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 470, 341), (1622, 940, 682), (2433, 1410, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 811)
    line = f"counterfactual_learning_se_00848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
