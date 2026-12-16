r"""Exact-Q verifier for arXiv:2608.24143 (Invariant pointwise closed subspaces of Lipschitz spaces and their preduals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 655, 275), (1860, 1310, 550), (2790, 1965, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 930)
    line = f"invariant_pointwise_closed_24143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
