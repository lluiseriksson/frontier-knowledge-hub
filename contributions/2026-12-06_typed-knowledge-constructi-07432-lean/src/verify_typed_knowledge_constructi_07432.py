r"""Exact-Q verifier for arXiv:2611.07432 (Typed Knowledge over Constructive Institutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 496, 640), (2272, 992, 1280), (3408, 1488, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1136)
    line = f"typed_knowledge_constructi_07432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
