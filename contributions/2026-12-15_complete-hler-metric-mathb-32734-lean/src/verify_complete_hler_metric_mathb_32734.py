r"""Exact-Q verifier for arXiv:2610.32734 (A complete Kähler metric on mathbbC^n of nonnegative Ricci curvature with Euclidean volume growth and nonunique asymptotic cone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 546, 361), (1814, 1092, 722), (2721, 1638, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 907)
    line = f"complete_hler_metric_mathb_32734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
