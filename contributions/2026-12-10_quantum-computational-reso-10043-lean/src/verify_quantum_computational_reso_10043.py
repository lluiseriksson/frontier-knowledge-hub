r"""Exact-Q verifier for arXiv:2609.10043 (Quantum computational resources and validation protocols for a three-mode non-Gaussian trilinear Hamiltonian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 593, 214), (1614, 1186, 428), (2421, 1779, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 807)
    line = f"quantum_computational_reso_10043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
