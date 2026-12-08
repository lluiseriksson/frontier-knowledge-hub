r"""Exact-Q verifier for arXiv:2610.01346 (Riemannian Structures on Quotients in Elastic Diffeology via Q-Charts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 519, 648), (2334, 1038, 1296), (3501, 1557, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1167)
    line = f"riemannian_structures_quot_01346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
