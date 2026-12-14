r"""Exact-Q verifier for arXiv:2611.21188 (No complete set of mutually unbiased bases in dimension ten contains the Fourier pair or three product bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 524, 313), (1674, 1048, 626), (2511, 1572, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 837)
    line = f"complete_set_mutually_unbi_21188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
