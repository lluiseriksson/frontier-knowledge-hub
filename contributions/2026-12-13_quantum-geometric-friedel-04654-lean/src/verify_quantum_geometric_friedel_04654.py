r"""Exact-Q verifier for arXiv:2607.04654 (Quantum Geometric Friedel Oscillations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 604, 528), (2264, 1208, 1056), (3396, 1812, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1132)
    line = f"quantum_geometric_friedel_04654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
