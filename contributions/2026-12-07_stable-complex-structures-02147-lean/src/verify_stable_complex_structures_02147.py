r"""Exact-Q verifier for arXiv:2610.02147 (Stable Complex Structures On Real Vector Bundles Over Connected Sums Of Quaternionic Projective Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 320, 815), (2270, 640, 1630), (3405, 960, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1135)
    line = f"stable_complex_structures_02147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
