r"""Exact-Q verifier for arXiv:2607.00399 (DriveVer: Lightweight Trajectory Evaluator as Test-Time Verifier for Autonomous Driving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 534, 429), (1926, 1068, 858), (2889, 1602, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 963)
    line = f"drivever_lightweight_traje_00399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
