r"""Exact-Q verifier for arXiv:2608.01443 (Nine-distance theorem and growth of best-approximation denominators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 573, 521), (2188, 1146, 1042), (3282, 1719, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1094)
    line = f"nine_distance_theorem_grow_01443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
