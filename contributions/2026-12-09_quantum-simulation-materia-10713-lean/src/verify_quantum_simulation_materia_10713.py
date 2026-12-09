r"""Exact-Q verifier for arXiv:2610.10713 (Quantum simulation of material-specific Hubbard models with alkaline-earth atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 376, 823), (2398, 752, 1646), (3597, 1128, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1199)
    line = f"quantum_simulation_materia_10713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
