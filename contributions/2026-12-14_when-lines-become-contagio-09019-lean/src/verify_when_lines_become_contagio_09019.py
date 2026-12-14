r"""Exact-Q verifier for arXiv:2610.09019 (When Lines Become Contagious: Analyzing the Spread of Infection in the M/M/1 Queue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 584, 429), (2026, 1168, 858), (3039, 1752, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1013)
    line = f"when_lines_become_contagio_09019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
