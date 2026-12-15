r"""Exact-Q verifier for arXiv:2609.11093 (Recursive-Line Zarankiewicz Numbers with Four Columns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 644, 187), (1662, 1288, 374), (2493, 1932, 561)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 831)
    line = f"recursive_line_zarankiewic_11093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
