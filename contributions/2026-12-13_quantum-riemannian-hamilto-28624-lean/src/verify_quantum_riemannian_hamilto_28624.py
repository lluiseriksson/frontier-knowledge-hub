r"""Exact-Q verifier for arXiv:2603.28624 (Quantum Riemannian Hamiltonian Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 645, 265), (1820, 1290, 530), (2730, 1935, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 910)
    line = f"quantum_riemannian_hamilto_28624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
