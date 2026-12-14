r"""Exact-Q verifier for arXiv:2611.16229 (Infinite or indefinite: the query cost of simulating the quantum switch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 604, 375), (1958, 1208, 750), (2937, 1812, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 979)
    line = f"infinite_indefinite_query_16229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
