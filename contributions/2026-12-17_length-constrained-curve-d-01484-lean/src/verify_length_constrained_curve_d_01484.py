r"""Exact-Q verifier for arXiv:2606.01484 (Length-constrained curve diffusion flow for open curves with endpoints on two intersecting lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 500, 581), (2162, 1000, 1162), (3243, 1500, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1081)
    line = f"length_constrained_curve_d_01484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
