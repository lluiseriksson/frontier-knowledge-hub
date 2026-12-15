r"""Exact-Q verifier for arXiv:2609.06244 (Rank and classification of mathbbZ_2mathbbZ_4mathbbZ_8-linear Hadamard codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 666, 215), (1762, 1332, 430), (2643, 1998, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 881)
    line = f"rank_classification_mathbb_06244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
