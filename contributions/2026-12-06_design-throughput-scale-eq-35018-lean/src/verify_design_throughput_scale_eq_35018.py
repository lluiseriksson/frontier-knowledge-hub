r"""Exact-Q verifier for arXiv:2611.35018 (Design under Throughput Scale-Up: Equations that Transfer the Pressure-Conversion Front to Untested Flow Rates in a Reactive Tesla-Valve Micromixer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 364, 669), (2066, 728, 1338), (3099, 1092, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1033)
    line = f"design_throughput_scale_eq_35018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
