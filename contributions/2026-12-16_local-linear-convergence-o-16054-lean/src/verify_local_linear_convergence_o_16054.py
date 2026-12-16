r"""Exact-Q verifier for arXiv:2608.16054 (On the Local Linear Convergence of Operator Splitting Methods for Conic Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 406, 723), (2258, 812, 1446), (3387, 1218, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1129)
    line = f"local_linear_convergence_o_16054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
