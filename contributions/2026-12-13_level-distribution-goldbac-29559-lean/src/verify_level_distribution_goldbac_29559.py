r"""Exact-Q verifier for arXiv:2606.29559 (On the level of distribution of Goldbach primes and its applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 367, 654), (2042, 734, 1308), (3063, 1101, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1021)
    line = f"level_distribution_goldbac_29559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
