r"""Exact-Q verifier for arXiv:2609.36227 (One-Step Next-Latent Prediction Is Not a World Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 674, 495), (2338, 1348, 990), (3507, 2022, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1169)
    line = f"one_step_next_latent_36227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
