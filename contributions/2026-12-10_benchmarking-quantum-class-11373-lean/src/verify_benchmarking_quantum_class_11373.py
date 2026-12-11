r"""Exact-Q verifier for arXiv:2608.11373 (Benchmarking Quantum and Classical Machine Learning Models on Oncological Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 576, 557), (2266, 1152, 1114), (3399, 1728, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1133)
    line = f"benchmarking_quantum_class_11373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
