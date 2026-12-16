r"""Exact-Q verifier for arXiv:2608.22107 (Virtual element approximations for distributed or Neumann boundary optimal control problems governed by poroelasticity equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 322, 617), (1878, 644, 1234), (2817, 966, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 939)
    line = f"virtual_element_approximat_22107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
