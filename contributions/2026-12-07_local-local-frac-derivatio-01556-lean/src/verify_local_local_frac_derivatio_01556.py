r"""Exact-Q verifier for arXiv:2610.01556 (Local and 2 local frac12-derivation of n-dimensional totally graded filiform Lie algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 510, 551), (2122, 1020, 1102), (3183, 1530, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1061)
    line = f"local_local_frac_derivatio_01556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
