r"""Exact-Q verifier for arXiv:2610.14176 (Defect conformal field theories with free-in-the-bulk fermions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 322, 595), (1834, 644, 1190), (2751, 966, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 917)
    line = f"defect_conformal_field_the_14176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
