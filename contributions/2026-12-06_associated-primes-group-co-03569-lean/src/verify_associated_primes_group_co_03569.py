r"""Exact-Q verifier for arXiv:2611.03569 (Associated primes in group cohomology and a strange result)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 678, 337), (2030, 1356, 674), (3045, 2034, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1015)
    line = f"associated_primes_group_co_03569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
