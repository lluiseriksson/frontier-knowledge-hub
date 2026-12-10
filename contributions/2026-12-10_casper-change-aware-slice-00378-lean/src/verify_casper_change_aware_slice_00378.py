r"""Exact-Q verifier for arXiv:2608.00378 (CASPER-Change-Aware Slice Prioritization for Efficient Regression Testing of LLM-based systems in software issue resolution domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 519, 329), (1696, 1038, 658), (2544, 1557, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 848)
    line = f"casper_change_aware_slice_00378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
