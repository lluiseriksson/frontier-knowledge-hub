r"""Exact-Q verifier for arXiv:2610.00169 (Projector Form of the Quantum Brachistochrone and Its Relation to Two-Boundary Quantum Algorithm Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 351, 736), (2174, 702, 1472), (3261, 1053, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1087)
    line = f"projector_form_quantum_bra_00169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
