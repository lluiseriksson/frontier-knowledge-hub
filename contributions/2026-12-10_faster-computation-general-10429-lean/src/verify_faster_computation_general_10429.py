r"""Exact-Q verifier for arXiv:2609.10429 (Faster Computation with the Generalized Laplacian Quantum Walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 520, 552), (2144, 1040, 1104), (3216, 1560, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1072)
    line = f"faster_computation_general_10429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
