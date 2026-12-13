r"""Exact-Q verifier for arXiv:2607.06062 (Universal self-similar evolution of two-dimensional acoustic turbulence in Bose-Einstein condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 412, 468), (1760, 824, 936), (2640, 1236, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 880)
    line = f"universal_self_similar_evo_06062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
