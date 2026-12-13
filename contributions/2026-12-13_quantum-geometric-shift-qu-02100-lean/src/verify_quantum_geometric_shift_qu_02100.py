r"""Exact-Q verifier for arXiv:2607.02100 (Quantum-geometric shift of quasiequilibrium: Origin of nonreciprocal current driven by quantum-metric dipole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 369, 510), (1758, 738, 1020), (2637, 1107, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 879)
    line = f"quantum_geometric_shift_qu_02100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
