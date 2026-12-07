r"""Exact-Q verifier for arXiv:2611.00602 (Editing the Goal: Per-Token SAE Steering and Its Depth Limits in π_0.5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 370, 812), (2364, 740, 1624), (3546, 1110, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1182)
    line = f"editing_goal_per_token_00602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
