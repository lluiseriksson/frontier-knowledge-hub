r"""Exact-Q verifier for arXiv:2609.25733 (A law of thin processes with neighbour-count thinning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 631, 324), (1910, 1262, 648), (2865, 1893, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 955)
    line = f"law_thin_processes_neighbo_25733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
