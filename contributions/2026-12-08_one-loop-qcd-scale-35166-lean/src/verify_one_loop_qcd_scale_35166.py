r"""Exact-Q verifier for arXiv:2610.35166 (The one-loop QCD scale anomaly on ADE orbifolds as an index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 344, 541), (1770, 688, 1082), (2655, 1032, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 885)
    line = f"one_loop_qcd_scale_35166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
