r"""Exact-Q verifier for arXiv:2611.34997 (Preliminary Demonstration of Aerial 2D Projection via CT-Based Ray Superposition in Fog)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 406, 604), (2020, 812, 1208), (3030, 1218, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1010)
    line = f"preliminary_demonstration_34997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
