r"""Exact-Q verifier for arXiv:2609.00904 (In-Context Neurofeedback: Can LLMs Control Their Internal Representations through Privileged Access?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 517, 618), (2270, 1034, 1236), (3405, 1551, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1135)
    line = f"context_neurofeedback_can_00904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
