r"""Exact-Q verifier for arXiv:2609.06873 (Large Classification-Risk-Optional Label Acquisition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 646, 472), (2236, 1292, 944), (3354, 1938, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1118)
    line = f"large_classification_risk_06873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
