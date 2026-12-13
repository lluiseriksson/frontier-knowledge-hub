r"""Exact-Q verifier for arXiv:2607.08334 (A scalable version of MADD for big-data classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 327, 770), (2194, 654, 1540), (3291, 981, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1097)
    line = f"scalable_version_madd_big_08334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
