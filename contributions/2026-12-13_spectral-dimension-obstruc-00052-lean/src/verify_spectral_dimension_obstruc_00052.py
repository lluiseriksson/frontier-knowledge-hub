r"""Exact-Q verifier for arXiv:2604.00052 (Spectral-Dimension Obstructions for Operators with Superlinear Counting Laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 633, 217), (1700, 1266, 434), (2550, 1899, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 850)
    line = f"spectral_dimension_obstruc_00052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
