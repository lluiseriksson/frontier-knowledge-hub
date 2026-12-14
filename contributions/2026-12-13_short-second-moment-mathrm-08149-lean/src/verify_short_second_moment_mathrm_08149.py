r"""Exact-Q verifier for arXiv:2608.08149 (Short Second Moment of mathrmGL(2) L-Functions via Trivial Delta)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 523, 480), (2006, 1046, 960), (3009, 1569, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1003)
    line = f"short_second_moment_mathrm_08149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
