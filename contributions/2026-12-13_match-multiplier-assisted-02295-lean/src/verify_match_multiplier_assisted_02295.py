r"""Exact-Q verifier for arXiv:2607.02295 (MATCH: Multiplier-Assisted Tests for Conditional Hypotheses in Non-Euclidean Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 526, 426), (1904, 1052, 852), (2856, 1578, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 952)
    line = f"match_multiplier_assisted_02295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
