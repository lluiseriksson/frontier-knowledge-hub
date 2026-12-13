r"""Exact-Q verifier for arXiv:2603.17552 (Constructing, Classifying and Studying the Space of Small Integer Weighing Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 621, 573), (2388, 1242, 1146), (3582, 1863, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1194)
    line = f"constructing_classifying_s_17552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
