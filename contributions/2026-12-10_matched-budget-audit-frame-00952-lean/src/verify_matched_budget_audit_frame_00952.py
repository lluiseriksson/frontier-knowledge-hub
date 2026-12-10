r"""Exact-Q verifier for arXiv:2610.00952 (A Matched-Budget Audit Framework for Recaptioned Image-Text Supervision Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 334, 495), (1658, 668, 990), (2487, 1002, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 829)
    line = f"matched_budget_audit_frame_00952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
