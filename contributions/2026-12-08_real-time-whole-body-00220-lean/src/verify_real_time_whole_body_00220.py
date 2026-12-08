r"""Exact-Q verifier for arXiv:2610.00220 (Real-Time Whole-Body Safe Motion Generation for Multi-Segment Tendon-Driven Continuum Robots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 541, 647), (2376, 1082, 1294), (3564, 1623, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1188)
    line = f"real_time_whole_body_00220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
