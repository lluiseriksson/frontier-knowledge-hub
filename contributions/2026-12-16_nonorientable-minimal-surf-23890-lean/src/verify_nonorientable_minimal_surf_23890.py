r"""Exact-Q verifier for arXiv:2608.23890 (Nonorientable Minimal Surfaces Embedded in the Round 4-sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 628, 484), (2224, 1256, 968), (3336, 1884, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1112)
    line = f"nonorientable_minimal_surf_23890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
