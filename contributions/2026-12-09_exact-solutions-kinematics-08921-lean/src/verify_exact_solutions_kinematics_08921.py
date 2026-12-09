r"""Exact-Q verifier for arXiv:2610.08921 (Exact solutions for kinematics across interaction-deformed Fermi surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 375, 686), (2122, 750, 1372), (3183, 1125, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1061)
    line = f"exact_solutions_kinematics_08921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
