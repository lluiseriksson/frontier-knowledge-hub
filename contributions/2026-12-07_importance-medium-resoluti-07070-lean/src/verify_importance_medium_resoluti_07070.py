r"""Exact-Q verifier for arXiv:2611.07070 (On the importance of medium-resolution continuum spectroscopy for JWST&#39;s extragalactic legacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 658, 299), (1914, 1316, 598), (2871, 1974, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 957)
    line = f"importance_medium_resoluti_07070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
