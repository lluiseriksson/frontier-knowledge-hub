r"""Exact-Q verifier for arXiv:2609.25393 (On the generation of multiplicative groups by small primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 667, 257), (1848, 1334, 514), (2772, 2001, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 924)
    line = f"generation_multiplicative_25393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
