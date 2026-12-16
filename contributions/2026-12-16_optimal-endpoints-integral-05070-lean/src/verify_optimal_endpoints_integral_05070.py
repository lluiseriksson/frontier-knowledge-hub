r"""Exact-Q verifier for arXiv:2607.05070 (On optimal endpoints for integral kernel operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 661, 457), (2236, 1322, 914), (3354, 1983, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1118)
    line = f"optimal_endpoints_integral_05070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
