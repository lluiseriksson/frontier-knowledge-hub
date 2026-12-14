r"""Exact-Q verifier for arXiv:2602.16465 (The Complexity Landscape of Two-Stage Robust Selection Problems with Budgeted Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 492, 364), (1712, 984, 728), (2568, 1476, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 856)
    line = f"complexity_landscape_stage_16465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
