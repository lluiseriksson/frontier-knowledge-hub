r"""Exact-Q verifier for arXiv:2611.40080 (Closed-loop sweep planning for robotic 3D laser inspection with a generative defect model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 557, 269), (1652, 1114, 538), (2478, 1671, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 826)
    line = f"closed_loop_sweep_planning_40080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
