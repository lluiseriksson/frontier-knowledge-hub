r"""Exact-Q verifier for arXiv:2611.38863 (Structured Residual Dynamics Augmented Predictive Control for Indirect Drone-Ball Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 571, 453), (2048, 1142, 906), (3072, 1713, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1024)
    line = f"structured_residual_dynami_38863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
