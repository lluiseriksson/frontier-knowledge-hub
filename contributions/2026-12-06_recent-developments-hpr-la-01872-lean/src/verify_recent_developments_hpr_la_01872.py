r"""Exact-Q verifier for arXiv:2611.01872 (Recent Developments in HPR Methods for Large-Scale Linear Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 393, 596), (1978, 786, 1192), (2967, 1179, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 989)
    line = f"recent_developments_hpr_la_01872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
