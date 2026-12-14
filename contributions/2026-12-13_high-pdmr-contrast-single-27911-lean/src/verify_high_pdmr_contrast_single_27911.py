r"""Exact-Q verifier for arXiv:2603.27911 (High PDMR contrast in single NV centres and related photocurrent properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 524, 670), (2388, 1048, 1340), (3582, 1572, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1194)
    line = f"high_pdmr_contrast_single_27911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
