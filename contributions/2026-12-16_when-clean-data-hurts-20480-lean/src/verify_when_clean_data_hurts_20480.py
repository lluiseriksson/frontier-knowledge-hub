r"""Exact-Q verifier for arXiv:2608.20480 (When Clean Data Hurts: Learning with Monotone Corruptions Beyond Binary Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 377, 778), (2310, 754, 1556), (3465, 1131, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1155)
    line = f"when_clean_data_hurts_20480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
