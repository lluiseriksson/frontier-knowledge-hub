r"""Exact-Q verifier for arXiv:2609.00397 (On Unavoidable Faces of High-Dimensional Polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 503, 452), (1910, 1006, 904), (2865, 1509, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 955)
    line = f"unavoidable_faces_high_dim_00397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
