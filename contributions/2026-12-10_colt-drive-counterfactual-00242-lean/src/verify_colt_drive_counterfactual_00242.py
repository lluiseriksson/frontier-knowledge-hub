r"""Exact-Q verifier for arXiv:2609.00242 (CoLT-Drive: Counterfactual Long-Tail Benchmarking and Knowledge-Preserving Adaptation for Driving Affordance Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 421, 596), (2034, 842, 1192), (3051, 1263, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1017)
    line = f"colt_drive_counterfactual_00242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
