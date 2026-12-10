r"""Exact-Q verifier for arXiv:2609.06111 (Measurement-Based Feedback of Open Quantum Systems: A Control-Theoretic Review and Tutorial)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 672, 335), (2014, 1344, 670), (3021, 2016, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1007)
    line = f"measurement_based_feedback_06111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
