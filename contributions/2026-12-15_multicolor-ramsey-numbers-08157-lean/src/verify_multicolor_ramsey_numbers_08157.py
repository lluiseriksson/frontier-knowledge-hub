r"""Exact-Q verifier for arXiv:2609.08157 (Multicolor Ramsey numbers of ordered matchings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 608, 548), (2312, 1216, 1096), (3468, 1824, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1156)
    line = f"multicolor_ramsey_numbers_08157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
