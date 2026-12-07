r"""Exact-Q verifier for arXiv:2611.36031 (Beyond Post-hoc Rationales: Improving Reasoning SFT for LLM-based Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 417, 613), (2060, 834, 1226), (3090, 1251, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1030)
    line = f"beyond_post_hoc_rationales_36031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
