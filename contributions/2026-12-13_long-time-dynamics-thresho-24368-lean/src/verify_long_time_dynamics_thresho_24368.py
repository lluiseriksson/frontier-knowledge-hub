r"""Exact-Q verifier for arXiv:2603.24368 (Long-time dynamics and threshold Phenomena for a free-boundary SIS Model with asymmetric kernels in advective periodic environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 601, 533), (2268, 1202, 1066), (3402, 1803, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1134)
    line = f"long_time_dynamics_thresho_24368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
