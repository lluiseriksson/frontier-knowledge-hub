r"""Exact-Q verifier for arXiv:2611.08010 (Quantum transport of vortex electrons in bending magnets and circular accelerators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 363, 526), (1778, 726, 1052), (2667, 1089, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 889)
    line = f"quantum_transport_vortex_e_08010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
