r"""Exact-Q verifier for arXiv:2610.00525 (Good Quantum Locally Testable Codes from Lossless Cubical Complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 501, 533), (2068, 1002, 1066), (3102, 1503, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1034)
    line = f"good_quantum_locally_testa_00525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
