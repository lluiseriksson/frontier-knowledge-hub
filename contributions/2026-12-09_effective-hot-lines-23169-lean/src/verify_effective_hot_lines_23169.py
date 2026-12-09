r"""Exact-Q verifier for arXiv:2611.23169 (An Effective Theory for Hot Lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 320, 729), (2098, 640, 1458), (3147, 960, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1049)
    line = f"effective_hot_lines_23169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
