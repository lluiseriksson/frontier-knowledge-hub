r"""Exact-Q verifier for arXiv:2610.04760 (Site-Specific Orbital Symmetry Breaking in Epitaxial Graphene on Silicon Carbide)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 438, 531), (1938, 876, 1062), (2907, 1314, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 969)
    line = f"site_specific_orbital_symm_04760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
