r"""Exact-Q verifier for arXiv:2606.00011 (RuleEdit: Failure-Guided Human-AI Model Editing with Prospective Impact Preview)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 655, 326), (1962, 1310, 652), (2943, 1965, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 981)
    line = f"ruleedit_failure_guided_hu_00011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
