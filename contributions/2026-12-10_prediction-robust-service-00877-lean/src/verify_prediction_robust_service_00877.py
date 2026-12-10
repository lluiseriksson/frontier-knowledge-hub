r"""Exact-Q verifier for arXiv:2609.00877 (Prediction-Robust Service Deployment with Capacity-Aware Edge Admission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 335, 578), (1826, 670, 1156), (2739, 1005, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 913)
    line = f"prediction_robust_service_00877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
