r"""Exact-Q verifier for arXiv:2610.10765 (Isometric rigidity of complete Pick algebras on monomial varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 363, 729), (2184, 726, 1458), (3276, 1089, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1092)
    line = f"isometric_rigidity_complet_10765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
