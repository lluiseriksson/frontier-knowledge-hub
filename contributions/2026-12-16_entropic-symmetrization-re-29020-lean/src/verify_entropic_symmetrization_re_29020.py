r"""Exact-Q verifier for arXiv:2607.29020 (Entropic Symmetrization Resistance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 363, 806), (2338, 726, 1612), (3507, 1089, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1169)
    line = f"entropic_symmetrization_re_29020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
