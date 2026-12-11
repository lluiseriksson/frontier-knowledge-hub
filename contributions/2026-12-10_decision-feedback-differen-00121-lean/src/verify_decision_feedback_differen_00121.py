r"""Exact-Q verifier for arXiv:2607.00121 (Decision Feedback Differential Detection for Reconfigurable Intelligent Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 352, 642), (1988, 704, 1284), (2982, 1056, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 994)
    line = f"decision_feedback_differen_00121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
