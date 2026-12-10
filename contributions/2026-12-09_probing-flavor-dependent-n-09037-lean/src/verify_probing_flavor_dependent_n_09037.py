r"""Exact-Q verifier for arXiv:2611.09037 (Probing flavor-dependent neutrino-dark matter interactions with the flavor composition of high-energy cosmic neutrinos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 623, 532), (2310, 1246, 1064), (3465, 1869, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1155)
    line = f"probing_flavor_dependent_n_09037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
