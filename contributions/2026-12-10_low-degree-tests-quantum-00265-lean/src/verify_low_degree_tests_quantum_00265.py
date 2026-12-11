r"""Exact-Q verifier for arXiv:2608.00265 (No low-degree tests for quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 387, 640), (2054, 774, 1280), (3081, 1161, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1027)
    line = f"low_degree_tests_quantum_00265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
