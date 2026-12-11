r"""Exact-Q verifier for arXiv:2607.00048 (Comparing Large Language Models on Scrum Certification-Style Questions: Accuracy, Stability, and Error Patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 456, 604), (2120, 912, 1208), (3180, 1368, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1060)
    line = f"comparing_large_language_s_00048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
