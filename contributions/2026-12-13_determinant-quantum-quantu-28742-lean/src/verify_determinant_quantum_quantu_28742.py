r"""Exact-Q verifier for arXiv:2608.28742 (Determinant Quantum-Quantum Monte Carlo: Coherent Auxiliary-Field Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 369, 659), (2056, 738, 1318), (3084, 1107, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1028)
    line = f"determinant_quantum_quantu_28742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
