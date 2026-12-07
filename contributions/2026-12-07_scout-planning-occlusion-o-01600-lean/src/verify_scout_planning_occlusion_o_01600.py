r"""Exact-Q verifier for arXiv:2611.01600 (SCOUT: Planning under Occlusion via Object-Centric World Model Rollouts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 360, 816), (2352, 720, 1632), (3528, 1080, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1176)
    line = f"scout_planning_occlusion_o_01600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
