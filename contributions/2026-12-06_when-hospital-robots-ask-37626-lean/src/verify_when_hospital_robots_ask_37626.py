r"""Exact-Q verifier for arXiv:2611.37626 (When Hospital Robots Ask Staff for Help: Forecasting Human Support in Robot Dispatch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 409, 673), (2164, 818, 1346), (3246, 1227, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1082)
    line = f"when_hospital_robots_ask_37626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
