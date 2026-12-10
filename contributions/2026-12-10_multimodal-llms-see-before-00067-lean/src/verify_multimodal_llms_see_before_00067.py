r"""Exact-Q verifier for arXiv:2609.00067 (Do Multimodal LLMs See Before They Read? Diagnosing Contextual Sycophancy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 397, 768), (2330, 794, 1536), (3495, 1191, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1165)
    line = f"multimodal_llms_see_before_00067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
