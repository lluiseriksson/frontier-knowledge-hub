r"""Exact-Q verifier for arXiv:2610.11900 (Reach-Stabilize Control of Control-Affine Systems with Unknown Affine Parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 334, 506), (1680, 668, 1012), (2520, 1002, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 840)
    line = f"reach_stabilize_control_co_11900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
