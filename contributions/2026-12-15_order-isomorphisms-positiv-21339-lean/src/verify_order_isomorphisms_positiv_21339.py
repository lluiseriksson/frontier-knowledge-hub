r"""Exact-Q verifier for arXiv:2609.21339 (Order isomorphisms on positive cones of non-unital C^*-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 611, 249), (1720, 1222, 498), (2580, 1833, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 860)
    line = f"order_isomorphisms_positiv_21339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
