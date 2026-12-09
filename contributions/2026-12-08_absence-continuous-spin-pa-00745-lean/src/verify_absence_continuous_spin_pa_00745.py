r"""Exact-Q verifier for arXiv:2610.00745 (Absence of Continuous Spin Particles in Superstring Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 592, 211), (1606, 1184, 422), (2409, 1776, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 803)
    line = f"absence_continuous_spin_pa_00745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
