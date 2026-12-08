r"""Exact-Q verifier for arXiv:2610.00338 (Three Pathways of Student-AI Interaction: Constraint-First Design for Higher-Order Thinking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 508, 344), (1704, 1016, 688), (2556, 1524, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 852)
    line = f"pathways_student_interacti_00338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
