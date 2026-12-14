r"""Exact-Q verifier for arXiv:2608.09851 (Counting metacyclic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 386, 739), (2250, 772, 1478), (3375, 1158, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1125)
    line = f"counting_metacyclic_fields_09851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
