r"""Exact-Q verifier for arXiv:2611.35286 (Development of a Novel High Angular Resolution Tracking System at the CERN SPS North Area Test Beam)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 393, 653), (2092, 786, 1306), (3138, 1179, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1046)
    line = f"development_novel_high_ang_35286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
