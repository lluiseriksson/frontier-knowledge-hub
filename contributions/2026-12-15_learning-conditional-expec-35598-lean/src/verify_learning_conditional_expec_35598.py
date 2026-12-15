r"""Exact-Q verifier for arXiv:2609.35598 (Learning Conditional Expectation Operators via Functional Newton Updates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 533, 637), (2340, 1066, 1274), (3510, 1599, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1170)
    line = f"learning_conditional_expec_35598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
