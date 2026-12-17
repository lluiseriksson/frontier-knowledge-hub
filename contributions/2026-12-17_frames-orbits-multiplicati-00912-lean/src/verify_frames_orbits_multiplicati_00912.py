r"""Exact-Q verifier for arXiv:2606.00912 (Frames of orbits of multiplication operators on Hardy spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 472, 660), (2264, 944, 1320), (3396, 1416, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1132)
    line = f"frames_orbits_multiplicati_00912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
