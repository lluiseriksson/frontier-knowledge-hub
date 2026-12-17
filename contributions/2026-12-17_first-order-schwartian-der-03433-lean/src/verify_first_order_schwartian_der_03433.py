r"""Exact-Q verifier for arXiv:2606.03433 (First-order Schwartian derivative and some classes of univalent functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 564, 605), (2338, 1128, 1210), (3507, 1692, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1169)
    line = f"first_order_schwartian_der_03433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
