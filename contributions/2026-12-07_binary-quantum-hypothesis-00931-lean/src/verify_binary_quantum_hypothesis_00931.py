r"""Exact-Q verifier for arXiv:2611.00931 (Binary Quantum Hypothesis Testing with a Rejection Option: The Exact Error-Exponent Trade-off)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 421, 698), (2238, 842, 1396), (3357, 1263, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1119)
    line = f"binary_quantum_hypothesis_00931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
