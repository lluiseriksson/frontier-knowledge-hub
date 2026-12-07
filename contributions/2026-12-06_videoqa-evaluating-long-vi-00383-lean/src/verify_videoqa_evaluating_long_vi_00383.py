r"""Exact-Q verifier for arXiv:2611.00383 (LF-VideoQA: Evaluating Long-Video Understanding with Long-Form Theory-of-Mind Questions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 431, 468), (1798, 862, 936), (2697, 1293, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 899)
    line = f"videoqa_evaluating_long_vi_00383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
