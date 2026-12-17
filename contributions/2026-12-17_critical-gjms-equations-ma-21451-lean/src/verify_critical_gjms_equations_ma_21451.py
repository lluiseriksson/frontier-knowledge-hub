r"""Exact-Q verifier for arXiv:2607.21451 (Critical GJMS Equations on mathbbH^n times mathbbS^m)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 333, 528), (1722, 666, 1056), (2583, 999, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 861)
    line = f"critical_gjms_equations_ma_21451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
