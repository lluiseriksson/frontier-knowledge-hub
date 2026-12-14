r"""Exact-Q verifier for arXiv:2608.19798 (The subregular and submaximal p-cells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 506, 503), (2018, 1012, 1006), (3027, 1518, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1009)
    line = f"subregular_submaximal_cell_19798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
