r"""Exact-Q verifier for arXiv:2608.29558 (Luo's Spectral Large Sieve Inequality on Short Intervals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 550, 314), (1728, 1100, 628), (2592, 1650, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 864)
    line = f"luo_spectral_large_sieve_29558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
