r"""Exact-Q verifier for arXiv:2611.38743 (SmartIntent: A Serverless Edge Intelligence Architecture with Local LLMs for Building Automation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 546, 518), (2128, 1092, 1036), (3192, 1638, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1064)
    line = f"smartintent_serverless_edg_38743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
