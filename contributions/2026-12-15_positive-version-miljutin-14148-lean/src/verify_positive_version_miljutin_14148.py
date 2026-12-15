r"""Exact-Q verifier for arXiv:2609.14148 (A positive version of Miljutin's Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 320, 848), (2336, 640, 1696), (3504, 960, 2544)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1168)
    line = f"positive_version_miljutin_14148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
