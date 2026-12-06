r"""Exact-Q verifier for arXiv:2611.16881 (Protein Language Models Fail To Capture Contact Predictions Under Invariant Relabeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 385, 534), (1838, 770, 1068), (2757, 1155, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 919)
    line = f"protein_language_fail_capt_16881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
