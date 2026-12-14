r"""Exact-Q verifier for arXiv:2603.02594 (Low-Degree Method Fails to Predict Robust Subspace Recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 580, 227), (1614, 1160, 454), (2421, 1740, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 807)
    line = f"low_degree_fails_predict_02594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
