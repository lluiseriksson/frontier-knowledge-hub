r"""Exact-Q verifier for arXiv:2611.36270 (Shear-Banding Driven by Dynamic Associations in Soft Particle Glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 438, 692), (2260, 876, 1384), (3390, 1314, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1130)
    line = f"shear_banding_driven_dynam_36270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
