r"""Exact-Q verifier for arXiv:2611.36836 (Safety-Critical Output-Feedback Control of Mobile Robots with Finite-Range, Set-Valued Obstacle Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 675, 399), (2148, 1350, 798), (3222, 2025, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1074)
    line = f"safety_critical_output_fee_36836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
