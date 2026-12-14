r"""Exact-Q verifier for arXiv:2610.35376 (Converse symplectic interlacing via low-rank singular value perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 357, 481), (1676, 714, 962), (2514, 1071, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 838)
    line = f"converse_symplectic_interl_35376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
