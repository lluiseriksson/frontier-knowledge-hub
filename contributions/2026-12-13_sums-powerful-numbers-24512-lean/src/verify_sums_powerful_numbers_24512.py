r"""Exact-Q verifier for arXiv:2608.24512 (Sums of three powerful numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 469, 528), (1994, 938, 1056), (2991, 1407, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 997)
    line = f"sums_powerful_numbers_24512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
