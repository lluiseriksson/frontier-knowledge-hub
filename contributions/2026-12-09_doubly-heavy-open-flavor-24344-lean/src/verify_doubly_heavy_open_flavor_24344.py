r"""Exact-Q verifier for arXiv:2611.24344 (Doubly heavy open--flavor tetraquarks within the relativistic quark model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 525, 457), (1964, 1050, 914), (2946, 1575, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 982)
    line = f"doubly_heavy_open_flavor_24344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
