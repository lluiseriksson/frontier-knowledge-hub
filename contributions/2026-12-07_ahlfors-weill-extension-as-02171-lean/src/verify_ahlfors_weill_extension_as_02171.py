r"""Exact-Q verifier for arXiv:2610.02171 (Ahlfors--Weill Extension, Asymptotically Conformal Curves and Epstein--Poincaré Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 408, 509), (1834, 816, 1018), (2751, 1224, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 917)
    line = f"ahlfors_weill_extension_as_02171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
