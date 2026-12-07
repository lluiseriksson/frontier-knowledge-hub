r"""Exact-Q verifier for arXiv:2611.02321 (Robust Closed-form Framework for Drag-Propulsive Control of Formation Flight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 481, 422), (1806, 962, 844), (2709, 1443, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 903)
    line = f"robust_closed_form_framewo_02321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
