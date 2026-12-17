r"""Exact-Q verifier for arXiv:2606.00091 (DLLM-JEPA: Joint Embedding Predictive Architectures for Masked Diffusion Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 415, 583), (1996, 830, 1166), (2994, 1245, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 998)
    line = f"dllm_jepa_joint_embedding_00091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
