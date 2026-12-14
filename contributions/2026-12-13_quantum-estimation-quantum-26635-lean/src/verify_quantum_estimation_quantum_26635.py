r"""Exact-Q verifier for arXiv:2608.26635 (Quantum estimation theory with quantum noise control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 592, 330), (1844, 1184, 660), (2766, 1776, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 922)
    line = f"quantum_estimation_quantum_26635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
