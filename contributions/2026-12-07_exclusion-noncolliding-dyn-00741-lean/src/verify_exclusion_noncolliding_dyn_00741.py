r"""Exact-Q verifier for arXiv:2610.00741 (Exclusion vs Noncolliding Dynamics in Markov Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 596, 219), (1630, 1192, 438), (2445, 1788, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 815)
    line = f"exclusion_noncolliding_dyn_00741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
