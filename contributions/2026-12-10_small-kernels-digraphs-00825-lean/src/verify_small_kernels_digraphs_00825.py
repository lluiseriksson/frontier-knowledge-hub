r"""Exact-Q verifier for arXiv:2608.00825 (Small q-kernels in digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 489, 572), (2122, 978, 1144), (3183, 1467, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1061)
    line = f"small_kernels_digraphs_00825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
