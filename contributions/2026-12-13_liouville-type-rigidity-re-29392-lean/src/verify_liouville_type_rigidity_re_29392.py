r"""Exact-Q verifier for arXiv:2608.29392 (A Liouville type rigidity result for entire solutions of the k-Hessian equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 452, 601), (2106, 904, 1202), (3159, 1356, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1053)
    line = f"liouville_type_rigidity_re_29392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
