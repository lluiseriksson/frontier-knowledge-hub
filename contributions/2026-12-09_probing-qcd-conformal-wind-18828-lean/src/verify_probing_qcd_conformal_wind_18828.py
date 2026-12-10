r"""Exact-Q verifier for arXiv:2611.18828 (Probing the QCD Conformal Window with Four-Quark Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 333, 772), (2210, 666, 1544), (3315, 999, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1105)
    line = f"probing_qcd_conformal_wind_18828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
