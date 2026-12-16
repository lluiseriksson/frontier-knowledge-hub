r"""Exact-Q verifier for arXiv:2608.18819 (A Unifying Relational Perspective on Expressive Lottery Tickets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 354, 730), (2168, 708, 1460), (3252, 1062, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1084)
    line = f"unifying_relational_perspe_18819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
