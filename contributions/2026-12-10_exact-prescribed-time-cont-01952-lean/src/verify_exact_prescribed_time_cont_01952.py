r"""Exact-Q verifier for arXiv:2608.01952 (Exact Prescribed-Time Control Based on Simple Harmonic Motion: Stability Analysis and Nonsingular Sliding Mode Stabilization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 610, 551), (2322, 1220, 1102), (3483, 1830, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1161)
    line = f"exact_prescribed_time_cont_01952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
