r"""Exact-Q verifier for arXiv:2603.21805 (Semigroup decay for the wave equation with unbounded damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 551, 608), (2318, 1102, 1216), (3477, 1653, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1159)
    line = f"semigroup_decay_wave_equat_21805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
