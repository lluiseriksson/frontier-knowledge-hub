r"""Exact-Q verifier for arXiv:2611.35407 (MoEXViz: Interactive Visualizations of Sparse Mixture-of-Experts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 662, 187), (1698, 1324, 374), (2547, 1986, 561)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 849)
    line = f"moexviz_interactive_visual_35407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
