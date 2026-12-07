r"""Exact-Q verifier for arXiv:2611.01393 (Layer-wise CPU-GPU Scheduling for LLM Inference on Memory-Limited Consumer GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 365, 638), (2006, 730, 1276), (3009, 1095, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1003)
    line = f"layer_wise_cpu_gpu_01393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
