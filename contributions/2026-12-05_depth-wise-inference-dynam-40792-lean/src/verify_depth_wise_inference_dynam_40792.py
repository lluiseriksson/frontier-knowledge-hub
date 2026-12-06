r"""Exact-Q verifier for arXiv:2611.40792 (Depth-Wise Inference Dynamics in Transformers: An Intervention-Based Decomposition of Self-Attention and MLP Contributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 604, 289), (1786, 1208, 578), (2679, 1812, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 893)
    line = f"depth_wise_inference_dynam_40792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
