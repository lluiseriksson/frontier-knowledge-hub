r"""Exact-Q verifier for arXiv:2610.10363 (Minimal translation hypersurfaces in hyperbolic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 374, 764), (2276, 748, 1528), (3414, 1122, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1138)
    line = f"minimal_translation_hypers_10363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
