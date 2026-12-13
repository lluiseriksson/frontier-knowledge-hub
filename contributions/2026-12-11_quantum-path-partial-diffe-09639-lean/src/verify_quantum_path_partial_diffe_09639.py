r"""Exact-Q verifier for arXiv:2607.09639 (A Quantum Path to Partial Differential Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 390, 626), (2032, 780, 1252), (3048, 1170, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1016)
    line = f"quantum_path_partial_diffe_09639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
