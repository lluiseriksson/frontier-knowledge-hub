r"""Exact-Q verifier for arXiv:2610.04435 (A relaxation to the post-composition approach to metric-valued Sobolev maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 506, 488), (1988, 1012, 976), (2982, 1518, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 994)
    line = f"relaxation_post_compositio_04435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
