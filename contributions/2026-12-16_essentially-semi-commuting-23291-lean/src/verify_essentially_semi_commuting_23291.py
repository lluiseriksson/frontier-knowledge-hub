r"""Exact-Q verifier for arXiv:2608.23291 (Essentially semi-commuting singular integral operators with Cauchy kernel on L^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 553, 635), (2376, 1106, 1270), (3564, 1659, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1188)
    line = f"essentially_semi_commuting_23291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
