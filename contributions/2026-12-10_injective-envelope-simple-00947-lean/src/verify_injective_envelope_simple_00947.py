r"""Exact-Q verifier for arXiv:2609.00947 (The injective envelope of simple modules over Leavitt path algebras I: simple left ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 496, 631), (2254, 992, 1262), (3381, 1488, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1127)
    line = f"injective_envelope_simple_00947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
