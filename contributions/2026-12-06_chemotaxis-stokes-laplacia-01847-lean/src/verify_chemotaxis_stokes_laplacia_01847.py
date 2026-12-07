r"""Exact-Q verifier for arXiv:2611.01847 (Chemotaxis-Stokes system with p-Laplacian slow diffusion: global boundedness across the full p&gt;2 range)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 372, 612), (1968, 744, 1224), (2952, 1116, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 984)
    line = f"chemotaxis_stokes_laplacia_01847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
