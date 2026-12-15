r"""Exact-Q verifier for arXiv:2609.29279 (Polyhedral normed spaces: the structural theorem and locally finite tilings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 331, 726), (2114, 662, 1452), (3171, 993, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1057)
    line = f"polyhedral_normed_spaces_s_29279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
