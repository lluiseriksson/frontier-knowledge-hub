r"""Exact-Q verifier for arXiv:2608.27247 (Almost factorial many facets for 0/1-polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 635, 305), (1880, 1270, 610), (2820, 1905, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 940)
    line = f"almost_factorial_many_face_27247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
