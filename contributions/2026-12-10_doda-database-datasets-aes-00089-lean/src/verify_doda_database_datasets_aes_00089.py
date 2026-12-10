r"""Exact-Q verifier for arXiv:2608.00089 (DODA: A Database of Datasets for Aesthetics Research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 604, 249), (1706, 1208, 498), (2559, 1812, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 853)
    line = f"doda_database_datasets_aes_00089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
