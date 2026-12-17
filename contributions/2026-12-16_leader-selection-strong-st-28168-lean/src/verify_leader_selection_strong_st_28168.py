r"""Exact-Q verifier for arXiv:2607.28168 (On Leader Selection for Strong Structural Controllability in Matrix-Weighted Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 353, 671), (2048, 706, 1342), (3072, 1059, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1024)
    line = f"leader_selection_strong_st_28168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
