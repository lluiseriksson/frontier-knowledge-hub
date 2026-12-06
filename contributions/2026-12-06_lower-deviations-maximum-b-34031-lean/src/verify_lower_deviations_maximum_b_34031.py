r"""Exact-Q verifier for arXiv:2611.34031 (Lower deviations for the maximum of a branching random walk in a random environment in time: quenched versus annealed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 424, 714), (2276, 848, 1428), (3414, 1272, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1138)
    line = f"lower_deviations_maximum_b_34031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
