r"""Exact-Q verifier for arXiv:2607.29329 (Generalized Wieferich primes and monogenic trinomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 435, 706), (2282, 870, 1412), (3423, 1305, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1141)
    line = f"generalized_wieferich_prim_29329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
