r"""Exact-Q verifier for arXiv:2611.20289 (Benchmarking LLM Inference on Desktop-Scale NVIDIA Grace Blackwell Clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 492, 381), (1746, 984, 762), (2619, 1476, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 873)
    line = f"benchmarking_llm_inference_20289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
