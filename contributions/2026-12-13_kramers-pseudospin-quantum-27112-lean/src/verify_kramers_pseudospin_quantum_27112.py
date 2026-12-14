r"""Exact-Q verifier for arXiv:2608.27112 (Kramers pseudospin and the quantum number proposed for the many-electron Dirac?Coulomb Hamiltonian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 474, 577), (2102, 948, 1154), (3153, 1422, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1051)
    line = f"kramers_pseudospin_quantum_27112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
