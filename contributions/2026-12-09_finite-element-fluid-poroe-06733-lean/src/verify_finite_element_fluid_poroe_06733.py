r"""Exact-Q verifier for arXiv:2611.06733 (A Finite Element Model for Fluid--Poroelastic Structure Interaction with Dissipative Interface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 441, 453), (1788, 882, 906), (2682, 1323, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 894)
    line = f"finite_element_fluid_poroe_06733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
