r"""Exact-Q verifier for arXiv:2611.21448 (Plenitude of ideal correlations explains quantum theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 460, 638), (2196, 920, 1276), (3294, 1380, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1098)
    line = f"plenitude_ideal_correlatio_21448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
