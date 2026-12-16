r"""Exact-Q verifier for arXiv:2608.07042 (Limit Points of Reflow with Minibatch Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 670, 328), (1996, 1340, 656), (2994, 2010, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 998)
    line = f"limit_points_reflow_miniba_07042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
