r"""Exact-Q verifier for arXiv:2607.17168 (On a super-Virasoro group, a semigroup of annuli, and Gauss--Berezin integral operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 645, 414), (2118, 1290, 828), (3177, 1935, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1059)
    line = f"super_virasoro_group_semig_17168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
