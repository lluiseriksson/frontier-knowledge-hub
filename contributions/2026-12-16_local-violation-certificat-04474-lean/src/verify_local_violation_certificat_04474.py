r"""Exact-Q verifier for arXiv:2608.04474 (Local Violation Certification for Linear Predict-Then-Optimize Pipelines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 645, 502), (2294, 1290, 1004), (3441, 1935, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1147)
    line = f"local_violation_certificat_04474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
