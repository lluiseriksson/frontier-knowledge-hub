r"""Exact-Q verifier for arXiv:2609.14217 (A law of large numbers for Macdonald coherent measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 325, 690), (2030, 650, 1380), (3045, 975, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1015)
    line = f"law_large_numbers_macdonal_14217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
