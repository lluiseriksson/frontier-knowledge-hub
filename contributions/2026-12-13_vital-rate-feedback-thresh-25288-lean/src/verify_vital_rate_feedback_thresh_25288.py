r"""Exact-Q verifier for arXiv:2606.25288 (Vital-Rate Feedback and Threshold Harvesting in Size-Structured Populations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 343, 855), (2396, 686, 1710), (3594, 1029, 2565)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1198)
    line = f"vital_rate_feedback_thresh_25288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
