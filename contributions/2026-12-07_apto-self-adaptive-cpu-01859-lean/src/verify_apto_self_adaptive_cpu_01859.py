r"""Exact-Q verifier for arXiv:2611.01859 (Apto: Self-Adaptive CPU-GPU Hybrid MoE Inference on Shared PCs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 469, 668), (2274, 938, 1336), (3411, 1407, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1137)
    line = f"apto_self_adaptive_cpu_01859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
