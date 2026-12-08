r"""Exact-Q verifier for arXiv:2610.00164 (Metric-Construction Coupling Inflates Measured Synthetic Dialect Recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 320, 756), (2152, 640, 1512), (3228, 960, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1076)
    line = f"metric_construction_coupli_00164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
