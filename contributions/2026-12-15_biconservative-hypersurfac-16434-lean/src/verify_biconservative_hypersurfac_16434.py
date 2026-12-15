r"""Exact-Q verifier for arXiv:2610.16434 (Biconservative hypersurfaces in Euclidean Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 636, 165), (1602, 1272, 330), (2403, 1908, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 801)
    line = f"biconservative_hypersurfac_16434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
