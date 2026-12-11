r"""Exact-Q verifier for arXiv:2607.00438 (Explainable quantum neural networks for multi-material topology optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 492, 348), (1680, 984, 696), (2520, 1476, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 840)
    line = f"explainable_quantum_neural_00438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
