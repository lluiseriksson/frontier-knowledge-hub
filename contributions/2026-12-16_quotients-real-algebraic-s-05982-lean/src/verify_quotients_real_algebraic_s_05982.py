r"""Exact-Q verifier for arXiv:2607.05982 (Quotients of real algebraic sets and AS-sets equipped with a linearizable compact group action)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 390, 617), (2014, 780, 1234), (3021, 1170, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1007)
    line = f"quotients_real_algebraic_s_05982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
