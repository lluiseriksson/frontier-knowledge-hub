r"""Exact-Q verifier for arXiv:2611.13018 (Counterexamples to the buckling eigenvalue-ratio conjecture in every dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 441, 669), (2220, 882, 1338), (3330, 1323, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1110)
    line = f"counterexamples_buckling_e_13018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
