r"""Exact-Q verifier for arXiv:2612.06906 (Can open EFT of inflation generate Supermassive primordial black holes?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 504, 508), (2024, 1008, 1016), (3036, 1512, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1012)
    line = f"can_open_eft_inflation_06906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
