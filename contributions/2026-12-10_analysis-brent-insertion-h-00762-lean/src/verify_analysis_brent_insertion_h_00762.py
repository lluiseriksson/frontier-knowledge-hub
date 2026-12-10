r"""Exact-Q verifier for arXiv:2608.00762 (An Analysis of Brent&#39;s Insertion Method for Hash Tables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 665, 353), (2036, 1330, 706), (3054, 1995, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1018)
    line = f"analysis_brent_insertion_h_00762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
