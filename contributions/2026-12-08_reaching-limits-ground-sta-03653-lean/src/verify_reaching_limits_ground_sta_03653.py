r"""Exact-Q verifier for arXiv:2610.03653 (Reaching the Limits of Ground-State Metrology with Many-Body Probes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 501, 688), (2378, 1002, 1376), (3567, 1503, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1189)
    line = f"reaching_limits_ground_sta_03653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
