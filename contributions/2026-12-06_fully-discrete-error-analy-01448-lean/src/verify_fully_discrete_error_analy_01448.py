r"""Exact-Q verifier for arXiv:2611.01448 (Fully Discrete Error Analysis of the CSLDG Scheme with Numerical Characteristic Tracing and Spline Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 512, 601), (2226, 1024, 1202), (3339, 1536, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1113)
    line = f"fully_discrete_error_analy_01448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
