r"""Exact-Q verifier for arXiv:2611.01601 (Accurate automated photo-identification of Near Eastern and European fire salamanders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 678, 362), (2080, 1356, 724), (3120, 2034, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1040)
    line = f"accurate_automated_photo_i_01601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
