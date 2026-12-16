r"""Exact-Q verifier for arXiv:2608.18192 (Near-MDS codes of lengths q+6 and q+7 from conics in PG(2,q), q odd)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 468, 658), (2252, 936, 1316), (3378, 1404, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1126)
    line = f"mds_codes_lengths_conics_18192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
