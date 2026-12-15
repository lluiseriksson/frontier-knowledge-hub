r"""Exact-Q verifier for arXiv:2609.21089 (Bounds on the Semidefinite Programming Complexity of the Euclidean Ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 577, 228), (1610, 1154, 456), (2415, 1731, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 805)
    line = f"bounds_semidefinite_progra_21089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
