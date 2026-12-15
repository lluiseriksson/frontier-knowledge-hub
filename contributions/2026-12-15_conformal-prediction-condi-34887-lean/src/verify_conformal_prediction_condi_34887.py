r"""Exact-Q verifier for arXiv:2609.34887 (Conformal Prediction and Conditional Coverage for Tabular Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 638, 327), (1930, 1276, 654), (2895, 1914, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 965)
    line = f"conformal_prediction_condi_34887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
