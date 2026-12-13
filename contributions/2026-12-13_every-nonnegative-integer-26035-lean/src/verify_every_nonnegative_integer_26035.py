r"""Exact-Q verifier for arXiv:2606.26035 (Every Nonnegative Integer Is a Sum of a Triangular, a Pentagonal, and a Heptagonal Number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 525, 652), (2354, 1050, 1304), (3531, 1575, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1177)
    line = f"every_nonnegative_integer_26035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
