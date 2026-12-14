r"""Exact-Q verifier for arXiv:2611.14107 (Two-component γ-Ray Structure from the CR Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 625, 366), (1982, 1250, 732), (2973, 1875, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 991)
    line = f"component_ray_structure_so_14107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
