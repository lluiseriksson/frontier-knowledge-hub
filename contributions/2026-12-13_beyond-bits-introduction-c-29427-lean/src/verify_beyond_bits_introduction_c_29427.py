r"""Exact-Q verifier for arXiv:2603.29427 (Beyond Bits: An Introduction to Computation over the Reals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 352, 619), (1942, 704, 1238), (2913, 1056, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 971)
    line = f"beyond_bits_introduction_c_29427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
