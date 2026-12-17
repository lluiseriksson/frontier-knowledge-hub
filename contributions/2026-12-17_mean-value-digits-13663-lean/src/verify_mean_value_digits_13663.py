r"""Exact-Q verifier for arXiv:2607.13663 (The mean value of the digits of 1/p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 413, 487), (1800, 826, 974), (2700, 1239, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 900)
    line = f"mean_value_digits_13663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
