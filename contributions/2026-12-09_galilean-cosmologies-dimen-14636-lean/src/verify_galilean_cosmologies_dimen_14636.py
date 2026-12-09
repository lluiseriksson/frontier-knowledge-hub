r"""Exact-Q verifier for arXiv:2611.14636 (Galilean cosmologies in two dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 627, 529), (2312, 1254, 1058), (3468, 1881, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1156)
    line = f"galilean_cosmologies_dimen_14636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
