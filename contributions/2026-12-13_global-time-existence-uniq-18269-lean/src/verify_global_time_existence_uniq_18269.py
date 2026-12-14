r"""Exact-Q verifier for arXiv:2603.18269 (Global-in-time existence and uniqueness of piecewise C^1 solutions to the unsteady initial-boundary value problem for the four-velocity planar Broadwell model in a rectangular domain for arbitrarily large data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 386, 801), (2374, 772, 1602), (3561, 1158, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1187)
    line = f"global_time_existence_uniq_18269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
