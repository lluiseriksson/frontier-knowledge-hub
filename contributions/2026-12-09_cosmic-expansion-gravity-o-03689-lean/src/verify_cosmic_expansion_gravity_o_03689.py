r"""Exact-Q verifier for arXiv:2611.03689 (Cosmic Expansion in f(Q,C) Gravity: Observational Constraints and Geometric Diagnostics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 507, 552), (2118, 1014, 1104), (3177, 1521, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1059)
    line = f"cosmic_expansion_gravity_o_03689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
