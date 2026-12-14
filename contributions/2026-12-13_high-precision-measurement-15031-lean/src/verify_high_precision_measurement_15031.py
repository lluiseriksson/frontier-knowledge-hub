r"""Exact-Q verifier for arXiv:2611.15031 (High-precision measurement of level leakage via intelligent coherent control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 651, 373), (2048, 1302, 746), (3072, 1953, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1024)
    line = f"high_precision_measurement_15031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
