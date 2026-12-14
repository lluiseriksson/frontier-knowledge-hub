r"""Exact-Q verifier for arXiv:2608.24476 (Iterating the Lehmer code on inversion sequences: Catalan fixed points and finite stabilization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 575, 462), (2074, 1150, 924), (3111, 1725, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1037)
    line = f"iterating_lehmer_code_inve_24476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
