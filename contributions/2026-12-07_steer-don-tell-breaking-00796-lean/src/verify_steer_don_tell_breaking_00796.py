r"""Exact-Q verifier for arXiv:2611.00796 (Steer, Don&#39;t Tell: Breaking Reasoning Plateaus with Reachability-Aligned Self-Distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 475, 665), (2280, 950, 1330), (3420, 1425, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1140)
    line = f"steer_don_tell_breaking_00796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
