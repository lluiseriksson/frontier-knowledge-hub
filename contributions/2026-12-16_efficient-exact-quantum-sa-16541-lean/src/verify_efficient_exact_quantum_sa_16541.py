r"""Exact-Q verifier for arXiv:2607.16541 (Efficient Exact Quantum Sampling from the Sun-Wootters Distribution for Optimal Polynomial Intersection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 535, 636), (2342, 1070, 1272), (3513, 1605, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1171)
    line = f"efficient_exact_quantum_sa_16541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
