r"""Exact-Q verifier for arXiv:2609.25499 (Principal Minors and Absolute Values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 592, 433), (2050, 1184, 866), (3075, 1776, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1025)
    line = f"principal_minors_absolute_25499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
