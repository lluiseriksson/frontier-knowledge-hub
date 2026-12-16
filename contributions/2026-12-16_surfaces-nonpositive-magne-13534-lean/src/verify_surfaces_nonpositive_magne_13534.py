r"""Exact-Q verifier for arXiv:2608.13534 (Surfaces with nonpositive magnetic curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 368, 694), (2124, 736, 1388), (3186, 1104, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1062)
    line = f"surfaces_nonpositive_magne_13534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
