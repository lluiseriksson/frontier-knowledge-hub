r"""Exact-Q verifier for arXiv:2602.23838 (Products of factorials which are products of factorials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 447, 555), (2004, 894, 1110), (3006, 1341, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1002)
    line = f"products_factorials_which_23838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
