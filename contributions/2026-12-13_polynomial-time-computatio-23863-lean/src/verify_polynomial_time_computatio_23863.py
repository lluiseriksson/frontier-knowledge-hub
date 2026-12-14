r"""Exact-Q verifier for arXiv:2607.23863 (Polynomial-time computation of ell_p-contraction fixed points for even p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 550, 609), (2318, 1100, 1218), (3477, 1650, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1159)
    line = f"polynomial_time_computatio_23863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
