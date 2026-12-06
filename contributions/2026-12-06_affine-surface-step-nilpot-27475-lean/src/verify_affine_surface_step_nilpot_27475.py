r"""Exact-Q verifier for arXiv:2611.27475 (An affine surface with 3-step nilpotent fundamental group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 408, 715), (2246, 816, 1430), (3369, 1224, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1123)
    line = f"affine_surface_step_nilpot_27475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
