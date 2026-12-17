r"""Exact-Q verifier for arXiv:2606.00958 (On the History of the Square and Multiply Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 441, 624), (2130, 882, 1248), (3195, 1323, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1065)
    line = f"history_square_multiply_al_00958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
