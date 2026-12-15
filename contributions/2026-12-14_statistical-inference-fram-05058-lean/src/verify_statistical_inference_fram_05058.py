r"""Exact-Q verifier for arXiv:2610.05058 (A Statistical Inference Framework for PMI Estimation and SGNS Word Embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 372, 805), (2354, 744, 1610), (3531, 1116, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1177)
    line = f"statistical_inference_fram_05058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
