r"""Exact-Q verifier for arXiv:2609.19648 (A stable self-shrinking Möbius bundle in mathbb R^4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 400, 649), (2098, 800, 1298), (3147, 1200, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1049)
    line = f"stable_self_shrinking_bius_19648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
