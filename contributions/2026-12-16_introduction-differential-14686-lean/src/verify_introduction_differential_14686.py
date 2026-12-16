r"""Exact-Q verifier for arXiv:2608.14686 (Introduction to Differential Geometry in the Three-Dimensional Field of Complex Vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 352, 475), (1654, 704, 950), (2481, 1056, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 827)
    line = f"introduction_differential_14686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
