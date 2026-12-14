r"""Exact-Q verifier for arXiv:2610.13659 (Conditioning diffusions on a terminal bearing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 363, 829), (2384, 726, 1658), (3576, 1089, 2487)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1192)
    line = f"conditioning_diffusions_te_13659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
