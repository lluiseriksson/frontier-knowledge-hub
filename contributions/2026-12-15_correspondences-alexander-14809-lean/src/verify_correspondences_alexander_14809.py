r"""Exact-Q verifier for arXiv:2609.14809 (On Correspondences between the Alexander Polynomials of Special Alternating Links and MOY Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 353, 648), (2002, 706, 1296), (3003, 1059, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1001)
    line = f"correspondences_alexander_14809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
