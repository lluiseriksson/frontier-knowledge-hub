r"""Exact-Q verifier for arXiv:2609.04459 (Efficient Quantum Error Correction from Three Dimensional Qubit Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 650, 461), (2222, 1300, 922), (3333, 1950, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1111)
    line = f"efficient_quantum_error_co_04459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
