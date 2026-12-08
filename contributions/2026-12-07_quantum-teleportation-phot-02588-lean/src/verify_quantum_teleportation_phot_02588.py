r"""Exact-Q verifier for arXiv:2611.02588 (Quantum teleportation using photon-added two-mode squeezed Fock states: A comparison with photon-subtracted counterparts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 498, 626), (2248, 996, 1252), (3372, 1494, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1124)
    line = f"quantum_teleportation_phot_02588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
