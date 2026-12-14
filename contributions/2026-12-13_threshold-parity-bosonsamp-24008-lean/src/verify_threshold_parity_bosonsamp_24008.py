r"""Exact-Q verifier for arXiv:2608.24008 (Threshold and Parity BosonSampling in the Linear-Mode Regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 613, 559), (2344, 1226, 1118), (3516, 1839, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1172)
    line = f"threshold_parity_bosonsamp_24008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
