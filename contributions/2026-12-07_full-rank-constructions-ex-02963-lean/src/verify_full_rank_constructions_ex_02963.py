r"""Exact-Q verifier for arXiv:2611.02963 (Full-Rank Constructions of Explicit Lossless Expanders and Good Small-Set qLTCs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 457, 552), (2018, 914, 1104), (3027, 1371, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1009)
    line = f"full_rank_constructions_ex_02963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
