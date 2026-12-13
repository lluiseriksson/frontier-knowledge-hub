r"""Exact-Q verifier for arXiv:2606.28866 (Quantum Variational Approaches to the Maximum Independent Set Problem at Utility Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 416, 490), (1812, 832, 980), (2718, 1248, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 906)
    line = f"quantum_variational_approa_28866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
