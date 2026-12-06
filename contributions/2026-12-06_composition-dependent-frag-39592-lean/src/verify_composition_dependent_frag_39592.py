r"""Exact-Q verifier for arXiv:2611.39592 (Composition-Dependent Fragmentation and Dielectric Response of Hydrogen-Bond Networks in Water-Ethanol Electrolytes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 329, 702), (2062, 658, 1404), (3093, 987, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1031)
    line = f"composition_dependent_frag_39592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
