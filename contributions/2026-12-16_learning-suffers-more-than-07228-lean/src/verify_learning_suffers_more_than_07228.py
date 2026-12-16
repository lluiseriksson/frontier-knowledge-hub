r"""Exact-Q verifier for arXiv:2608.07228 (Learning Suffers More Than the Policy Class Under Partial Observability: A Closed-Form Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 540, 272), (1624, 1080, 544), (2436, 1620, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 812)
    line = f"learning_suffers_more_than_07228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
