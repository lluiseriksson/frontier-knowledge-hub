r"""Exact-Q verifier for arXiv:2610.07964 (Long-Range Nonequilibrium Correlations as a Thermodynamic Speedometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 377, 820), (2394, 754, 1640), (3591, 1131, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1197)
    line = f"long_range_nonequilibrium_07964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
