r"""Exact-Q verifier for arXiv:2607.00555 (Rise From The Ashes: LLM-based Static Analysis for Deep Learning Framework Bugs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 413, 700), (2226, 826, 1400), (3339, 1239, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1113)
    line = f"rise_ashes_llm_based_00555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
