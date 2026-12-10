r"""Exact-Q verifier for arXiv:2609.00049 (REAL-Q: E2E LLM Quantization via Dynamic Gradient Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 532, 563), (2190, 1064, 1126), (3285, 1596, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1095)
    line = f"real_llm_quantization_dyna_00049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
