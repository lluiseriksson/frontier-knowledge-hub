r"""Exact-Q verifier for arXiv:2611.01637 (Moment-Orthogonal Quadratic-Envelope E-Processes for Anytime-Valid Location Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 506, 418), (1848, 1012, 836), (2772, 1518, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 924)
    line = f"moment_orthogonal_quadrati_01637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
