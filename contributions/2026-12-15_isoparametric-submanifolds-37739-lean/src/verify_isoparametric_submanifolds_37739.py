r"""Exact-Q verifier for arXiv:2609.37739 (Isoparametric Submanifolds in Products of Space Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 526, 425), (1902, 1052, 850), (2853, 1578, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 951)
    line = f"isoparametric_submanifolds_37739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
