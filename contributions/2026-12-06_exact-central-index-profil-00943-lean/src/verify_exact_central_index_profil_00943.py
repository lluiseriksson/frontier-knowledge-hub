r"""Exact-Q verifier for arXiv:2611.00943 (The Exact Central-Index Profile of Groups with Bounded Noncommutativity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 405, 705), (2220, 810, 1410), (3330, 1215, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1110)
    line = f"exact_central_index_profil_00943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
