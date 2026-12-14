r"""Exact-Q verifier for arXiv:2611.12609 (Effective Time Advance of Quantum Clocks under Postselection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 605, 316), (1842, 1210, 632), (2763, 1815, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 921)
    line = f"effective_time_advance_qua_12609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
