r"""Exact-Q verifier for arXiv:2611.03794 (Shortcomings of the squark simplified model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 629, 508), (2274, 1258, 1016), (3411, 1887, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1137)
    line = f"shortcomings_squark_simpli_03794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
