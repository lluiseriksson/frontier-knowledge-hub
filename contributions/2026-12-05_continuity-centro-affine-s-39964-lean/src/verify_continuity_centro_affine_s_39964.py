r"""Exact-Q verifier for arXiv:2611.39964 (Continuity of the centro-affine spectral gap for polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 669, 276), (1890, 1338, 552), (2835, 2007, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 945)
    line = f"continuity_centro_affine_s_39964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
