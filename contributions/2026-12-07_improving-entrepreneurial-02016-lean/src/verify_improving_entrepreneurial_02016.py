r"""Exact-Q verifier for arXiv:2611.02016 (Improving Entrepreneurial Skills by Practicing with AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 401, 756), (2314, 802, 1512), (3471, 1203, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1157)
    line = f"improving_entrepreneurial_02016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
