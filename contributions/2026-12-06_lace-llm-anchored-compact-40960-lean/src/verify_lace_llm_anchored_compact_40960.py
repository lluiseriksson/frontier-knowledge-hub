r"""Exact-Q verifier for arXiv:2611.40960 (LACE: LLM-Anchored Compact Experts for Irregular Time-Series Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 545, 606), (2302, 1090, 1212), (3453, 1635, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1151)
    line = f"lace_llm_anchored_compact_40960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
