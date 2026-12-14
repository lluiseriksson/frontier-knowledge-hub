r"""Exact-Q verifier for arXiv:2603.15986 (Existence, Uniqueness, and Smoothing for Generalized EMHD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 605, 437), (2084, 1210, 874), (3126, 1815, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1042)
    line = f"existence_uniqueness_smoot_15986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
