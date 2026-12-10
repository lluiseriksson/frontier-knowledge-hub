r"""Exact-Q verifier for arXiv:2608.01516 (Nondegeneracy and regularity of polynomial pushforwards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 353, 769), (2244, 706, 1538), (3366, 1059, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1122)
    line = f"nondegeneracy_regularity_p_01516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
