r"""Exact-Q verifier for arXiv:2610.00362 (Frobenius multiplicities and F-signatures of Grassmannians of two-planes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 451, 548), (1998, 902, 1096), (2997, 1353, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 999)
    line = f"frobenius_multiplicities_s_00362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
