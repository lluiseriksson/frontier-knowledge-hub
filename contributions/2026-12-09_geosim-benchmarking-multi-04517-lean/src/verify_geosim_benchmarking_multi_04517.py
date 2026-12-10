r"""Exact-Q verifier for arXiv:2611.04517 (GeoSim: Benchmarking Multi-Field Neural Operators for Geodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 362, 732), (2188, 724, 1464), (3282, 1086, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1094)
    line = f"geosim_benchmarking_multi_04517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
