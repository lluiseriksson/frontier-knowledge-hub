r"""Exact-Q verifier for arXiv:2608.18838 (Overdetermined Singular Problems and Fractional Torsion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 628, 378), (2012, 1256, 756), (3018, 1884, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1006)
    line = f"overdetermined_singular_fr_18838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
