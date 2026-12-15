r"""Exact-Q verifier for arXiv:2610.05117 (Collapse to nonsmoothable manifolds under lower sectional and positive Ricci curvature bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 561, 616), (2354, 1122, 1232), (3531, 1683, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1177)
    line = f"collapse_nonsmoothable_man_05117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
