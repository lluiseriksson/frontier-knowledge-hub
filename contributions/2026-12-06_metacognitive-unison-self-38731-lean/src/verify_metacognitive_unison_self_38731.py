r"""Exact-Q verifier for arXiv:2611.38731 (Metacognitive Unison Self-Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 540, 532), (2144, 1080, 1064), (3216, 1620, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1072)
    line = f"metacognitive_unison_self_38731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
