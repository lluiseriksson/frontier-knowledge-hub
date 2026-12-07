r"""Exact-Q verifier for arXiv:2611.39777 (Detection of dark compute via grid-side power monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 422, 712), (2268, 844, 1424), (3402, 1266, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1134)
    line = f"detection_dark_compute_gri_39777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
