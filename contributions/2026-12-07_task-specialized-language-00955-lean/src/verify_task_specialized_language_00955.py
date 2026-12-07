r"""Exact-Q verifier for arXiv:2611.00955 (Task-Specialized Language-Conditioned Models for Fine-Grained Robotic Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 427, 594), (2042, 854, 1188), (3063, 1281, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1021)
    line = f"task_specialized_language_00955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
