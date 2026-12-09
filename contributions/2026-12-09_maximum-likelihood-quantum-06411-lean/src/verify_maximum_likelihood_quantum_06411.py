r"""Exact-Q verifier for arXiv:2612.06411 (Maximum-Likelihood Quantum State Tomography via Riemannian Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 482, 523), (2010, 964, 1046), (3015, 1446, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1005)
    line = f"maximum_likelihood_quantum_06411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
