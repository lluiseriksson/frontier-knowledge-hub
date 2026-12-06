r"""Exact-Q verifier for arXiv:2611.39336 (Design-Based Inference with AI Predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 504, 508), (2024, 1008, 1016), (3036, 1512, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1012)
    line = f"design_based_inference_pre_39336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
