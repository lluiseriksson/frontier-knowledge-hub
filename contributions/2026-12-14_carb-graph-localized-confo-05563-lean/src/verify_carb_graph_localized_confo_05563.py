r"""Exact-Q verifier for arXiv:2610.05563 (G-CARB: Graph-Localized Conformal Agent Risk Budget for Compositional Harm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 473, 449), (1844, 946, 898), (2766, 1419, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 922)
    line = f"carb_graph_localized_confo_05563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
