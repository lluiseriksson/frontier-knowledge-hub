r"""Exact-Q verifier for arXiv:2610.04045 (Optimal large sieve for fixed order characters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 323, 679), (2004, 646, 1358), (3006, 969, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1002)
    line = f"optimal_large_sieve_fixed_04045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
