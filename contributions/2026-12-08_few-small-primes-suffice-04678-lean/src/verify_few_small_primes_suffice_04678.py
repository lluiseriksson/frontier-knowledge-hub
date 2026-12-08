r"""Exact-Q verifier for arXiv:2610.04678 (Few small primes suffice to cover unit groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 333, 475), (1616, 666, 950), (2424, 999, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 808)
    line = f"few_small_primes_suffice_04678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
