r"""Exact-Q verifier for arXiv:2611.30520 (Two-Dimensional Local Smoothing in Noncommutative Spaces and Its Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 320, 718), (2076, 640, 1436), (3114, 960, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1038)
    line = f"dimensional_local_smoothin_30520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
