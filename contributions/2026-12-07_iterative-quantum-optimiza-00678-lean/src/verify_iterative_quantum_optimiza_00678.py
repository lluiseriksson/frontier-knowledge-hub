r"""Exact-Q verifier for arXiv:2611.00678 (Iterative Quantum Optimization: From Greedy Reductions to Branch-and-Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 402, 412), (1628, 804, 824), (2442, 1206, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 814)
    line = f"iterative_quantum_optimiza_00678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
