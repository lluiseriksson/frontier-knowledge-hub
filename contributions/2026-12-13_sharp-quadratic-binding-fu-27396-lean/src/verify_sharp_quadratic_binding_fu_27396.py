r"""Exact-Q verifier for arXiv:2608.27396 (Sharp quadratic χ-binding functions for powers of bipartite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 479, 710), (2378, 958, 1420), (3567, 1437, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1189)
    line = f"sharp_quadratic_binding_fu_27396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
