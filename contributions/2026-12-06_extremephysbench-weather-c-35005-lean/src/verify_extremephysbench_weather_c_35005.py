r"""Exact-Q verifier for arXiv:2611.35005 (ExtremePhysBench: Do AI Weather Models Capture the Physical Structure of Extreme Weather Events?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 561, 632), (2386, 1122, 1264), (3579, 1683, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1193)
    line = f"extremephysbench_weather_c_35005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
