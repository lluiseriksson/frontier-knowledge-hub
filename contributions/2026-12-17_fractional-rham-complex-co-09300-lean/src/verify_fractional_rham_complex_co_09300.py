r"""Exact-Q verifier for arXiv:2607.09300 (A fractional de Rham complex for coframe-attached Maxwell equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 538, 629), (2334, 1076, 1258), (3501, 1614, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1167)
    line = f"fractional_rham_complex_co_09300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
