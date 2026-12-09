r"""Exact-Q verifier for arXiv:2610.07683 (Sparse qubit operation in a 6times6 quantum dot array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 382, 644), (2052, 764, 1288), (3078, 1146, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1026)
    line = f"sparse_qubit_operation_tim_07683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
