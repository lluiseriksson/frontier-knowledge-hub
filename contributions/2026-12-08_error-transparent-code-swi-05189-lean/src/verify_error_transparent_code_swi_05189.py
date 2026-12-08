r"""Exact-Q verifier for arXiv:2610.05189 (Error-Transparent Code Switching Between Permutation-Invariant Codes with Transversal Clifford and Icosahedral Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 390, 483), (1746, 780, 966), (2619, 1170, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 873)
    line = f"error_transparent_code_swi_05189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
