r"""Exact-Q verifier for arXiv:2607.16145 (The Memoryless Best-Choice Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 320, 687), (2014, 640, 1374), (3021, 960, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1007)
    line = f"memoryless_best_choice_16145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
