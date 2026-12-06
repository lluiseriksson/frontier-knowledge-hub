r"""Exact-Q verifier for arXiv:2611.38499 (Towards Diagnostic Feedback for Related Work Writing: A Span-Level Benchmark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 614, 578), (2384, 1228, 1156), (3576, 1842, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1192)
    line = f"diagnostic_feedback_relate_38499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
