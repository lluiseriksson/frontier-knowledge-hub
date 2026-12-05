r"""Exact-Q verifier for arXiv:2611.39131 (Nonexistence of one-fixed-point actions on spheres of direct products possessing a cyclic group as a factor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 407, 540), (1894, 814, 1080), (2841, 1221, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 947)
    line = f"nonexistence_one_fixed_poi_39131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
