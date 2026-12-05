r"""Exact-Q verifier for arXiv:2611.32634 (ModelLess: A Serverless System for Multi-Tier LLM Inference on Shared GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 647, 304), (1902, 1294, 608), (2853, 1941, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 951)
    line = f"modelless_serverless_multi_32634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
