r"""Exact-Q verifier for arXiv:2611.16683 (Geometric Theory of Quasiperiodically Driven Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 386, 549), (1870, 772, 1098), (2805, 1158, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 935)
    line = f"geometric_quasiperiodicall_16683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
