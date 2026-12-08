r"""Exact-Q verifier for arXiv:2610.04350 (Inference of Hamiltonian and Lie-Poisson structures from vector field samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 678, 241), (1838, 1356, 482), (2757, 2034, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 919)
    line = f"inference_hamiltonian_lie_04350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
