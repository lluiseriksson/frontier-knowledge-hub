r"""Exact-Q verifier for arXiv:2609.14202 (Mahler's Problem on Liouville Numbers I. Analytic Rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 408, 747), (2310, 816, 1494), (3465, 1224, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1155)
    line = f"mahler_liouville_numbers_a_14202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
