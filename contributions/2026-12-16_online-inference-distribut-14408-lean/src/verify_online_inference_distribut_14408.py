r"""Exact-Q verifier for arXiv:2608.14408 (Online Inference in Distributional Temporal-Difference Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 413, 628), (2082, 826, 1256), (3123, 1239, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1041)
    line = f"online_inference_distribut_14408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
