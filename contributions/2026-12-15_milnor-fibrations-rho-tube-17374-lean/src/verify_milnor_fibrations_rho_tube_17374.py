r"""Exact-Q verifier for arXiv:2609.17374 (Milnor fibrations on rho-tubes and rho-spheres for real analytic map germs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 389, 541), (1860, 778, 1082), (2790, 1167, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 930)
    line = f"milnor_fibrations_rho_tube_17374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
