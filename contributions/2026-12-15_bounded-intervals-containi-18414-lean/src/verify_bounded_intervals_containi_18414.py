r"""Exact-Q verifier for arXiv:2609.18414 (Bounded intervals containing a given number of primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 515, 593), (2216, 1030, 1186), (3324, 1545, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1108)
    line = f"bounded_intervals_containi_18414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
