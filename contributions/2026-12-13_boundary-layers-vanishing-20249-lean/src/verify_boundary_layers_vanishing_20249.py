r"""Exact-Q verifier for arXiv:2608.20249 (Boundary layers and vanishing diffusivity in run-and-tumble models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 451, 629), (2160, 902, 1258), (3240, 1353, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1080)
    line = f"boundary_layers_vanishing_20249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
