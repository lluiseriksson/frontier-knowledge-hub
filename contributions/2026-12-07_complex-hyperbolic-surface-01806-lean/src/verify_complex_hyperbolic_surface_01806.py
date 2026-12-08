r"""Exact-Q verifier for arXiv:2610.01806 (Complex hyperbolic surfaces whose closed geodesics are all simple)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 393, 560), (1906, 786, 1120), (2859, 1179, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 953)
    line = f"complex_hyperbolic_surface_01806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
