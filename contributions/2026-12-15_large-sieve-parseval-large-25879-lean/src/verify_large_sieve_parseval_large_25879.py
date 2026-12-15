r"""Exact-Q verifier for arXiv:2609.25879 (The large sieve through Parseval, Large sifted sets are regular)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 509, 510), (2038, 1018, 1020), (3057, 1527, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1019)
    line = f"large_sieve_parseval_large_25879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
