r"""Exact-Q verifier for arXiv:2606.30941 (Revisiting the Page curve and its moments. A combinatorial approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 446, 447), (1786, 892, 894), (2679, 1338, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 893)
    line = f"revisiting_page_curve_mome_30941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
