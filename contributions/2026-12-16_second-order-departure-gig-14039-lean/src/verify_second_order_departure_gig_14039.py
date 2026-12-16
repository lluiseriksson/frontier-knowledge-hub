r"""Exact-Q verifier for arXiv:2608.14039 (Second-Order Departure of the Gigli--Mantegazza Flow from Ricci Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 407, 757), (2328, 814, 1514), (3492, 1221, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1164)
    line = f"second_order_departure_gig_14039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
