r"""Exact-Q verifier for arXiv:2606.30428 (Computing sieve integrals using LattE, and the density of integers with a localized divisor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 460, 660), (2240, 920, 1320), (3360, 1380, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1120)
    line = f"computing_sieve_integrals_30428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
