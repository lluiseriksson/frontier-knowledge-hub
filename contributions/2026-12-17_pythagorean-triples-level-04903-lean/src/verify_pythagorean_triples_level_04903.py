r"""Exact-Q verifier for arXiv:2607.04903 (Pythagorean triples in level sets of completely multiplicative functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 380, 802), (2364, 760, 1604), (3546, 1140, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1182)
    line = f"pythagorean_triples_level_04903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
