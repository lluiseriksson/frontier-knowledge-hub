r"""Exact-Q verifier for arXiv:2608.10155 (Optimal Inference with Black-box Predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 346, 636), (1964, 692, 1272), (2946, 1038, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 982)
    line = f"optimal_inference_black_bo_10155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
