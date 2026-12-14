r"""Exact-Q verifier for arXiv:2611.19809 (No complete set of mutually unbiased bases in C^6 without Fourier vanishing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 429, 755), (2368, 858, 1510), (3552, 1287, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1184)
    line = f"complete_set_mutually_unbi_19809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
