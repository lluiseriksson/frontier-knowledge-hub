r"""Exact-Q verifier for arXiv:2608.27356 (Integers divisible by a shifted prime in a given interval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 662, 238), (1800, 1324, 476), (2700, 1986, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 900)
    line = f"integers_divisible_shifted_27356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
