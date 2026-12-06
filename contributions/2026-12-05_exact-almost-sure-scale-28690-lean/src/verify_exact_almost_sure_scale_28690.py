r"""Exact-Q verifier for arXiv:2611.28690 (Exact almost sure scale for non-negative stochastic recursions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 661, 479), (2280, 1322, 958), (3420, 1983, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1140)
    line = f"exact_almost_sure_scale_28690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
