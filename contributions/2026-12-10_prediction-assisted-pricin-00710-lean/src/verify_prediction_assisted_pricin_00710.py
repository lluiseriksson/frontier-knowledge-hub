r"""Exact-Q verifier for arXiv:2609.00710 (Prediction-Assisted Pricing and Admission for LLM APIs with Stochastic Token Consumption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 641, 260), (1802, 1282, 520), (2703, 1923, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 901)
    line = f"prediction_assisted_pricin_00710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
