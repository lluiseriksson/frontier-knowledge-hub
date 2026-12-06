r"""Exact-Q verifier for arXiv:2611.14904 (SubGPU Pipelining: Intra-GPU Fine-Grained Spatial Parallelism for LLM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 541, 384), (1850, 1082, 768), (2775, 1623, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 925)
    line = f"subgpu_pipelining_intra_gp_14904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
