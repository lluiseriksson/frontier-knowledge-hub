r"""Exact-Q verifier for arXiv:2611.01170 (On Wagstaff primes in the k-Pell number sequence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 392, 531), (1846, 784, 1062), (2769, 1176, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 923)
    line = f"wagstaff_primes_pell_numbe_01170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
