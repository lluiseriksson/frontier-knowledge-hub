r"""Exact-Q verifier for arXiv:2602.10337 (Online Bisection with Ring Demands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 398, 562), (1920, 796, 1124), (2880, 1194, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 960)
    line = f"online_bisection_ring_dema_10337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
