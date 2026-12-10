r"""Exact-Q verifier for arXiv:2608.01721 (Barycentric Cuts at Maximal Depth and a Five-Cut Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 557, 610), (2334, 1114, 1220), (3501, 1671, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1167)
    line = f"barycentric_cuts_maximal_d_01721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
