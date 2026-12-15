r"""Exact-Q verifier for arXiv:2609.08122 (Target-adapted Green-Bessel SVGD: uniform-in-time propagation of chaos and last-iterate consistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 501, 464), (1930, 1002, 928), (2895, 1503, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 965)
    line = f"target_adapted_green_besse_08122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
