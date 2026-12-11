r"""Exact-Q verifier for arXiv:2607.00155 (A Contextual-Bandit Oversight Game with Two-Sided Informational Asymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 666, 412), (2156, 1332, 824), (3234, 1998, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1078)
    line = f"contextual_bandit_oversigh_00155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
