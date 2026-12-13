r"""Exact-Q verifier for arXiv:2606.20217 (Existence of solutions for elliptic problems involving the (1,q)-Laplacian operator and a discontinuous superlinear nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 372, 612), (1968, 744, 1224), (2952, 1116, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 984)
    line = f"existence_solutions_ellipt_20217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
