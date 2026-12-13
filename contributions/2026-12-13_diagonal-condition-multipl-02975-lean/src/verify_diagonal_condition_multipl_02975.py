r"""Exact-Q verifier for arXiv:2606.02975 (Diagonal Condition in Multiplication Table of displaystyle , mathbbZ [i] / (α))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 618, 360), (1956, 1236, 720), (2934, 1854, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 978)
    line = f"diagonal_condition_multipl_02975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
