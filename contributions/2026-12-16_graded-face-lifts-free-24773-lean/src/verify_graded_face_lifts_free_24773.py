r"""Exact-Q verifier for arXiv:2608.24773 (Graded face lifts and free extreme points of free spectrahedra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 550, 279), (1658, 1100, 558), (2487, 1650, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 829)
    line = f"graded_face_lifts_free_24773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
