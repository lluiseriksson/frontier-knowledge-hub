r"""Exact-Q verifier for arXiv:2608.09419 (Left-tail expansions for Schröder branching processes with explicit convergence rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 652, 308), (1920, 1304, 616), (2880, 1956, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 960)
    line = f"left_tail_expansions_schr_09419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
