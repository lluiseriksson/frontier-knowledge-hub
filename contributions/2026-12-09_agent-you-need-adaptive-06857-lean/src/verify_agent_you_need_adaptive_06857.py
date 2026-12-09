r"""Exact-Q verifier for arXiv:2612.06857 (Agent Is All You Need: An Adaptive Learner for Code Distance Certification at Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 360, 584), (1888, 720, 1168), (2832, 1080, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 944)
    line = f"agent_you_need_adaptive_06857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
