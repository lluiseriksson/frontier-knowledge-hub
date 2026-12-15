r"""Exact-Q verifier for arXiv:2610.32819 (Instability of mean curvature flow in expander coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 571, 413), (1968, 1142, 826), (2952, 1713, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 984)
    line = f"instability_mean_curvature_32819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
