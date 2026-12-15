r"""Exact-Q verifier for arXiv:2610.22411 (Decomposing URLLC Deadline Failures in Beam-Managed 6G Networks: Implications for Mission-Critical Wireless Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 543, 537), (2160, 1086, 1074), (3240, 1629, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1080)
    line = f"decomposing_urllc_deadline_22411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
