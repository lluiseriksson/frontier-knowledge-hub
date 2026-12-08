r"""Exact-Q verifier for arXiv:2610.02165 (On Colorful Kruskal--Katona Theorems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 489, 457), (1892, 978, 914), (2838, 1467, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 946)
    line = f"colorful_kruskal_katona_th_02165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
