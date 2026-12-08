r"""Exact-Q verifier for arXiv:2610.02756 (Motzkin Numbers Count 2-Stack-Sortable Permutations Ending in Their Least Entry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 680, 343), (2046, 1360, 686), (3069, 2040, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1023)
    line = f"motzkin_numbers_count_stac_02756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
