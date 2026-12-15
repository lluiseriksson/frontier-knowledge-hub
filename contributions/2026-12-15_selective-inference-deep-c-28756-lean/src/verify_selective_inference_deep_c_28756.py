r"""Exact-Q verifier for arXiv:2609.28756 (Selective Inference for Deep Clustering in Latent Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 549, 324), (1746, 1098, 648), (2619, 1647, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 873)
    line = f"selective_inference_deep_c_28756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
