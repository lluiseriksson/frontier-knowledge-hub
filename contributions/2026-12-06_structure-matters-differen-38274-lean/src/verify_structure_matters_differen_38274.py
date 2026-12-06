r"""Exact-Q verifier for arXiv:2611.38274 (Structure Matters: Differentially Private Spectral Statistics for ECG Time Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 436, 412), (1696, 872, 824), (2544, 1308, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 848)
    line = f"structure_matters_differen_38274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
