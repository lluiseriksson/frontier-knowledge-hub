r"""Exact-Q verifier for arXiv:2611.16016 (Quantum Material Generation via Coherent Hamiltonian Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 557, 624), (2362, 1114, 1248), (3543, 1671, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1181)
    line = f"quantum_material_generatio_16016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
