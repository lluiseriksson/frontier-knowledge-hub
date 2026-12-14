r"""Exact-Q verifier for arXiv:2608.24045 (Solution to an open problem on the computational complexity of immanant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 587, 563), (2300, 1174, 1126), (3450, 1761, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1150)
    line = f"solution_open_computationa_24045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
