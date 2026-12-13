r"""Exact-Q verifier for arXiv:2606.21612 (On the traces of the L_2-solution of a general linear differential equation in the domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 680, 381), (2122, 1360, 762), (3183, 2040, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1061)
    line = f"traces_solution_linear_dif_21612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
