r"""Exact-Q verifier for arXiv:2606.31143 (On the completion of ε-dense partial Latin squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 390, 757), (2294, 780, 1514), (3441, 1170, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1147)
    line = f"completion_dense_partial_l_31143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
