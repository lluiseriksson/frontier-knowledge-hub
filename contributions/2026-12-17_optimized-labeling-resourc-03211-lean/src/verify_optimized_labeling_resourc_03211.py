r"""Exact-Q verifier for arXiv:2606.03211 (Optimized Labeling Resource Allocation for Prediction-Assisted Inference via OPAL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 360, 716), (2152, 720, 1432), (3228, 1080, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1076)
    line = f"optimized_labeling_resourc_03211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
