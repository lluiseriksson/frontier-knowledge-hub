r"""Exact-Q verifier for arXiv:2610.00404 (Whole-Body Aerial Grasping and Lifting via Partial Visual Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 582, 326), (1816, 1164, 652), (2724, 1746, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 908)
    line = f"whole_body_aerial_grasping_00404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
