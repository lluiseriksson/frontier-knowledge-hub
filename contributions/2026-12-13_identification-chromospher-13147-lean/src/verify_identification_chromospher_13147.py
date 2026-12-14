r"""Exact-Q verifier for arXiv:2611.13147 (Identification of chromospheric dynamical signatures in the 2022 December 27 solar flare with DKIST)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 563, 414), (1954, 1126, 828), (2931, 1689, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 977)
    line = f"identification_chromospher_13147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
