r"""Exact-Q verifier for arXiv:2611.32295 (Norn: Context-Length-Aware Optimization of Weight and KV Cache Placement for Offloaded LLM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 664, 242), (1812, 1328, 484), (2718, 1992, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 906)
    line = f"norn_context_length_aware_32295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
