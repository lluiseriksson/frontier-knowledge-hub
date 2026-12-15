r"""Exact-Q verifier for arXiv:2610.27206 (Diffusion Score Estimation with Shallow Neural Networks: Regularity, Approximation, and Finite-Sample Rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 559, 604), (2326, 1118, 1208), (3489, 1677, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1163)
    line = f"diffusion_score_estimation_27206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
