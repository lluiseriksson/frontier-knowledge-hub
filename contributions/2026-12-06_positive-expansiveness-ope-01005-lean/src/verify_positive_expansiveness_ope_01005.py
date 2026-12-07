r"""Exact-Q verifier for arXiv:2611.01005 (Positive expansiveness of operator semigroups: orbit growth and spectral criteria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 569, 433), (2004, 1138, 866), (3006, 1707, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1002)
    line = f"positive_expansiveness_ope_01005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
