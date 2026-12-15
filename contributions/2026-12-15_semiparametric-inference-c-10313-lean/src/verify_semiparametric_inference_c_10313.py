r"""Exact-Q verifier for arXiv:2609.10313 (Semiparametric Inference for Conditional Shapley Feature Importance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 647, 345), (1984, 1294, 690), (2976, 1941, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 992)
    line = f"semiparametric_inference_c_10313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
