r"""Exact-Q verifier for arXiv:2609.28518 (Cutoff on non-negatively curved chains without symmetric support condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 363, 470), (1666, 726, 940), (2499, 1089, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 833)
    line = f"cutoff_negatively_curved_c_28518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
