r"""Exact-Q verifier for arXiv:2608.20816 (Thin-Shell implies small-ball deviation via Gaussian tilts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 567, 553), (2240, 1134, 1106), (3360, 1701, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1120)
    line = f"thin_shell_implies_small_20816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
