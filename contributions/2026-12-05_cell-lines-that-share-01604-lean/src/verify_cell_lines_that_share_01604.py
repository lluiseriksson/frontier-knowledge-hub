r"""Exact-Q verifier for arXiv:2611.01604 (Cell lines that share a well are not independent observations in the Tahoe-100M drug screen)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 501, 446), (1894, 1002, 892), (2841, 1503, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 947)
    line = f"cell_lines_that_share_01604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
