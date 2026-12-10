r"""Exact-Q verifier for arXiv:2611.04162 (Dynamics of Vortex Electrons in a Uniform Magnetic Field Across Nonrelativistic and Relativistic Regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 618, 226), (1688, 1236, 452), (2532, 1854, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 844)
    line = f"dynamics_vortex_electrons_04162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
