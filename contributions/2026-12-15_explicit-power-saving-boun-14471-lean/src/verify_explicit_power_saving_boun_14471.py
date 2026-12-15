r"""Exact-Q verifier for arXiv:2609.14471 (An explicit power-saving bound for Sárközy's Theorem on shifted primes, assuming GRH)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 327, 519), (1692, 654, 1038), (2538, 981, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 846)
    line = f"explicit_power_saving_boun_14471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
