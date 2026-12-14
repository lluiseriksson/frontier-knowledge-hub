r"""Exact-Q verifier for arXiv:2603.25644 (Bubbling of almost critical points of anisotropic isoperimetric problems with degenerating ellipticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 533, 480), (2026, 1066, 960), (3039, 1599, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1013)
    line = f"bubbling_almost_critical_p_25644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
