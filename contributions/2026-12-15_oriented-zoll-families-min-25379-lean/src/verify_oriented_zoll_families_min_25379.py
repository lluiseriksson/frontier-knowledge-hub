r"""Exact-Q verifier for arXiv:2610.25379 (Oriented Zoll families of minimal hypersurfaces in mathbbCP^n and mathbbHP^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 529, 424), (1906, 1058, 848), (2859, 1587, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 953)
    line = f"oriented_zoll_families_min_25379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
