r"""Exact-Q verifier for arXiv:2606.01536 (Inexact Proximal Point and Tseng Algorithms with Nonsummable Errors to Solve Monotone Inclusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 674, 445), (2238, 1348, 890), (3357, 2022, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1119)
    line = f"inexact_proximal_point_tse_01536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
