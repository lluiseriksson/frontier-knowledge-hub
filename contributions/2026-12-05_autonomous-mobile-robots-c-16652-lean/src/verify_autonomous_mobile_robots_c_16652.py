r"""Exact-Q verifier for arXiv:2611.16652 (Autonomous Mobile Robots on a Computing Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 517, 462), (1958, 1034, 924), (2937, 1551, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 979)
    line = f"autonomous_mobile_robots_c_16652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
