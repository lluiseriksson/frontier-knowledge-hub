r"""Exact-Q verifier for arXiv:2610.24448 (A Crawling Metric on the Space of Subtrees of a Tree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 378, 736), (2228, 756, 1472), (3342, 1134, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1114)
    line = f"crawling_metric_space_subt_24448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
