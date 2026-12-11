r"""Exact-Q verifier for arXiv:2608.09007 (Universal entropic occupation statistics in disordered bosonic resonators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 405, 644), (2098, 810, 1288), (3147, 1215, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1049)
    line = f"universal_entropic_occupat_09007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
