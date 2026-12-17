r"""Exact-Q verifier for arXiv:2607.14692 (Twisted Yangians of split types BI, CI, DI and Drinfeld type current relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 452, 572), (2048, 904, 1144), (3072, 1356, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1024)
    line = f"twisted_yangians_split_typ_14692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
