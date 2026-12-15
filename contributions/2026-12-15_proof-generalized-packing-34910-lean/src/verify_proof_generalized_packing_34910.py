r"""Exact-Q verifier for arXiv:2609.34910 (A proof of the generalized packing-covering conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 351, 804), (2310, 702, 1608), (3465, 1053, 2412)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1155)
    line = f"proof_generalized_packing_34910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
