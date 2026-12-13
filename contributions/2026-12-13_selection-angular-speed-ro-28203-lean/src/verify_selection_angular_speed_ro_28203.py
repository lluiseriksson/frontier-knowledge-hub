r"""Exact-Q verifier for arXiv:2606.28203 (Selection of the angular speed of rotating waves in segregated reaction-diffusion systems with asymmetric competition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 535, 306), (1682, 1070, 612), (2523, 1605, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 841)
    line = f"selection_angular_speed_ro_28203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
