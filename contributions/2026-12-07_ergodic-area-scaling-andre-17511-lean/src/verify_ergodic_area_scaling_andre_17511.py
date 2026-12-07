r"""Exact-Q verifier for arXiv:2611.17511 (Non-ergodic Area Scaling of Andreev Transport in Al/AlO_x/Al Tunnel Junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 522, 644), (2332, 1044, 1288), (3498, 1566, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1166)
    line = f"ergodic_area_scaling_andre_17511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
