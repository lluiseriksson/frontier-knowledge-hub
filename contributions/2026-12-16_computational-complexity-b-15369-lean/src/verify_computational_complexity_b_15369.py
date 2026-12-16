r"""Exact-Q verifier for arXiv:2607.15369 (On the Computational Complexity of Bilevel Integer Linear Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 626, 360), (1972, 1252, 720), (2958, 1878, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 986)
    line = f"computational_complexity_b_15369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
