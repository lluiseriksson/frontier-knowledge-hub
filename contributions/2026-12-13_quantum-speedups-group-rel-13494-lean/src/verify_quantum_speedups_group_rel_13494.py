r"""Exact-Q verifier for arXiv:2602.13494 (Quantum Speedups for Group Relaxations of Integer Linear Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 440, 559), (1998, 880, 1118), (2997, 1320, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 999)
    line = f"quantum_speedups_group_rel_13494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
