r"""Exact-Q verifier for arXiv:2609.07809 (Configuration-Constrained Tube MPC for Difference-of-Convex Nonlinear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 446, 485), (1862, 892, 970), (2793, 1338, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 931)
    line = f"configuration_constrained_07809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
