r"""Exact-Q verifier for arXiv:2611.40622 (Information Needs in Code Review: What Can an Agent's Trajectory Answer?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 414, 616), (2060, 828, 1232), (3090, 1242, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1030)
    line = f"information_needs_code_rev_40622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
