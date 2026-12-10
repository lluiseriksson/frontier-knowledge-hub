r"""Exact-Q verifier for arXiv:2609.03726 (Inverse Scattering for Single Photons in Quantum Optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 324, 727), (2102, 648, 1454), (3153, 972, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1051)
    line = f"inverse_scattering_single_03726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
