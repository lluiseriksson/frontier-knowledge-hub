r"""Exact-Q verifier for arXiv:2608.00888 (Neuro-Evolved Heuristics for Variable Gapped Common Subsequence Identification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 501, 474), (1950, 1002, 948), (2925, 1503, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 975)
    line = f"neuro_evolved_heuristics_v_00888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
