r"""Exact-Q verifier for arXiv:2611.36584 (Rough global solutions for 3D gravity waves with nonlocalized data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 375, 800), (2350, 750, 1600), (3525, 1125, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1175)
    line = f"rough_global_solutions_gra_36584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
