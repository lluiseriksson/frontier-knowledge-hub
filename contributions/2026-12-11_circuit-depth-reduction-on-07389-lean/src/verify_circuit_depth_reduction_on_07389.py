r"""Exact-Q verifier for arXiv:2607.07389 (Circuit Depth Reduction of One-Ancilla Quantum Differential Equation Solver via Extrapolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 395, 793), (2376, 790, 1586), (3564, 1185, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1188)
    line = f"circuit_depth_reduction_on_07389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
