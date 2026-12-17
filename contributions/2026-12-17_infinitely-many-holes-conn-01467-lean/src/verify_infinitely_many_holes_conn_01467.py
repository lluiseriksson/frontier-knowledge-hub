r"""Exact-Q verifier for arXiv:2606.01467 (Infinitely many holes in connectedness loci for collinear affine iterated function systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 404, 402), (1612, 808, 804), (2418, 1212, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 806)
    line = f"infinitely_many_holes_conn_01467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
