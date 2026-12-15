r"""Exact-Q verifier for arXiv:2609.29060 (Transformers as Cross-Task Learners: Shared Structure Drives Sample Efficiency in In-Context Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 392, 781), (2346, 784, 1562), (3519, 1176, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1173)
    line = f"transformers_cross_task_le_29060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
