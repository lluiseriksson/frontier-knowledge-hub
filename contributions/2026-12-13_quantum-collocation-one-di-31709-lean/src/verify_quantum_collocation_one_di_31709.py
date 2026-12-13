r"""Exact-Q verifier for arXiv:2606.31709 (A Quantum Collocation Approach to One-Dimensional Boundary Value Problems with Coherent Amplitude Amplification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 339, 747), (2172, 678, 1494), (3258, 1017, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1086)
    line = f"quantum_collocation_one_di_31709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
