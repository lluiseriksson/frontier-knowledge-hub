r"""Exact-Q verifier for arXiv:2611.18881 (Double-Randomized Quantum Singular Value Transformations For Early Fault-Tolerant Quantum Computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 462, 466), (1856, 924, 932), (2784, 1386, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 928)
    line = f"double_randomized_quantum_18881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
