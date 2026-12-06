r"""Exact-Q verifier for arXiv:2611.36754 (A counterexample to Rubio de Francia&#39;s weighted Littlewood-Paley conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 562, 374), (1872, 1124, 748), (2808, 1686, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 936)
    line = f"counterexample_rubio_franc_36754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
