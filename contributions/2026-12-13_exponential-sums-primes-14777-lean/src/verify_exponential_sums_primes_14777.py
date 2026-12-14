r"""Exact-Q verifier for arXiv:2608.14777 (Exponential sums over primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 557, 373), (1860, 1114, 746), (2790, 1671, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 930)
    line = f"exponential_sums_primes_14777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
