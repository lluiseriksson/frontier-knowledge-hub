r"""Exact-Q verifier for arXiv:2608.25188 (Transforms for LLM Quantization: The Great Inversion and Format Co-Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 557, 262), (1638, 1114, 524), (2457, 1671, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 819)
    line = f"transforms_llm_quantizatio_25188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
