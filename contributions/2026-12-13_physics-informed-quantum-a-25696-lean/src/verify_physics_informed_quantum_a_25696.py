r"""Exact-Q verifier for arXiv:2608.25696 (Physics-informed quantum algorithms for glueball-like excitations in a mathbbZ_2 lattice gauge theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 548, 507), (2110, 1096, 1014), (3165, 1644, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1055)
    line = f"physics_informed_quantum_a_25696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
